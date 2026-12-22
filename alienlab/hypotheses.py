"""Submitted hypotheses: format check, a small expression language, and the held-out test runner.

A hypothesis is {"law", "inputs": {name: unit}, "output": {"quantity", "unit"}, "parameters": {name: {"value", "unit"}},
"expression", "domain", "auxiliary", "evidence"}; parameters, domain and auxiliary are optional. auxiliary lists unchanged
laws as equations "name = expression". Expressions are parsed into an allowlisted AST and
evaluated here, never with eval. A test passes when |prediction - reference| <= max(abs_tol, rel_tol * |reference|).
"""
import ast
import math
import re


def _round_number(value, digits=None):
    if isinstance(value, int) and isinstance(digits, int) and digits < -value.bit_length():
        return 0
    return round(value, digits)


FUNCTIONS = {"exp": math.exp, "log": math.log, "ln": math.log, "log10": math.log10, "log2": math.log2,
             "sqrt": math.sqrt, "sin": math.sin, "cos": math.cos, "tan": math.tan, "asin": math.asin,
             "acos": math.acos, "atan": math.atan, "atan2": math.atan2, "sinh": math.sinh, "cosh": math.cosh,
             "tanh": math.tanh, "abs": abs, "min": min, "max": max, "floor": math.floor, "ceil": math.ceil,
             "round": _round_number, "erf": math.erf, "erfc": math.erfc}
CONSTANTS = {"pi": math.pi, "e": math.e}
NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\Z")
BINARY = {ast.Add: lambda a, b: a + b, ast.Sub: lambda a, b: a - b, ast.Mult: lambda a, b: a * b,
          ast.Div: lambda a, b: a / b, ast.Pow: lambda a, b: a ** b, ast.Mod: lambda a, b: a % b}
COMPARE = {ast.Lt: lambda a, b: a < b, ast.LtE: lambda a, b: a <= b, ast.Gt: lambda a, b: a > b,
           ast.GtE: lambda a, b: a >= b, ast.Eq: lambda a, b: a == b, ast.NotEq: lambda a, b: a != b}
MAX_EXPRESSION = 2000
MAX_INTEGER_BITS = 65_536
MAX_RELATION_ATTEMPTS = 4096
FIELDS = {"law", "inputs", "output", "parameters", "expression", "domain", "auxiliary", "evidence"}


class _PredictionLimitExceeded(Exception):
    pass


def parse(expression):
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("expression must be a non-empty string")
    if len(expression) > MAX_EXPRESSION:
        raise ValueError(f"expression longer than {MAX_EXPRESSION} characters")
    try:
        tree = ast.parse(expression.strip(), mode="eval").body
    except SyntaxError as exc:
        raise ValueError(f"syntax error: {exc.msg}") from None
    for node in ast.walk(tree):
        allowed = (isinstance(node, (ast.BinOp, ast.UnaryOp, ast.IfExp, ast.Compare, ast.BoolOp, ast.Name, ast.Dict,
                                     ast.Subscript, ast.Load, ast.And, ast.Or, ast.USub, ast.UAdd, ast.Not))
                   or type(node) in BINARY or type(node) in COMPARE
                   or (isinstance(node, ast.Constant) and isinstance(node.value, (int, float, str))
                       and not isinstance(node.value, bool))
                   or (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in FUNCTIONS
                       and not node.keywords))
        if not allowed:
            raise ValueError(f"not allowed in an expression: {type(node).__name__}"
                             + (f" {ast.unparse(node)}" if isinstance(node, (ast.Call, ast.Attribute)) else ""))
        if isinstance(node, ast.Subscript) and not isinstance(node.value, ast.Dict):
            raise ValueError("indexing is allowed only on a literal mapping such as {'a': 1, 'b': 2}[k]")
    return tree


def names(tree):
    called = {id(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call)}
    return {node.id for node in ast.walk(tree) if isinstance(node, ast.Name) and id(node) not in called}


def evaluate(tree, values, resolve=None):
    # None where the expression is undefined (division by zero, domain error, overflow)
    def run(node):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            if node.id in values:
                return values[node.id]
            if node.id in CONSTANTS:
                return CONSTANTS[node.id]
            return resolve(node.id) if resolve else values[node.id]
        if isinstance(node, ast.BinOp):
            left, right = run(node.left), run(node.right)
            op = type(node.op)
            if op is ast.Pow:
                if isinstance(right, (int, float)) and abs(right) > 1e4:
                    raise OverflowError
                if isinstance(left, int) and isinstance(right, int) and left.bit_length() * right > MAX_INTEGER_BITS:
                    raise OverflowError
            if op in (ast.Mult, ast.Mod) and (isinstance(left, str) or isinstance(right, str)):
                raise TypeError  # These operators are numeric, including for categorical inputs.
            result = BINARY[op](left, right)
            if isinstance(result, int) and result.bit_length() > MAX_INTEGER_BITS:
                raise OverflowError
            return result
        if isinstance(node, ast.UnaryOp):
            value = run(node.operand)
            return -value if isinstance(node.op, ast.USub) else (not value) if isinstance(node.op, ast.Not) else value
        if isinstance(node, ast.IfExp):
            return run(node.body) if run(node.test) else run(node.orelse)
        if isinstance(node, ast.Compare):
            left = run(node.left)
            for op, comparator in zip(node.ops, node.comparators):
                right = run(comparator)
                if not COMPARE[type(op)](left, right):
                    return False
                left = right
            return True
        if isinstance(node, ast.BoolOp):
            results = (run(v) for v in node.values)
            return all(results) if isinstance(node.op, ast.And) else any(results)
        if isinstance(node, ast.Dict):
            return {run(k): run(v) for k, v in zip(node.keys, node.values)}
        if isinstance(node, ast.Subscript):
            return run(node.value)[run(node.slice)]
        return FUNCTIONS[node.func.id](*[run(a) for a in node.args])
    try:
        value = run(tree)
        if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value):
            return float(value)
    except (ArithmeticError, ValueError, TypeError, KeyError, RecursionError):
        return None
    return None


def unit_text(unit):
    return " ".join(str(unit).split())


def equation(text):
    """(output name, tree) of an auxiliary equation "name = expression"."""
    if not isinstance(text, str) or "=" not in text:
        raise ValueError("write it as an equation 'name = expression'")
    left, right = text.split("=", 1)
    if right.startswith("=") or not NAME.match(left.strip()):
        raise ValueError("the left side must be a single variable name")
    return left.strip(), parse(right)


def check(hypotheses, brief):
    # syntax and signature errors only; nothing here depends on the hidden laws
    variables = {v["name"]: v for v in brief["variables"]}
    if not isinstance(hypotheses, list):
        return ["hypotheses must be a list of dicts"]
    if not all(isinstance(h, dict) for h in hypotheses):
        return [f"hypothesis {i}: must be a dict" for i, h in enumerate(hypotheses, 1) if not isinstance(h, dict)]
    outputs = {h["output"]["quantity"] for h in hypotheses if isinstance(h.get("output"), dict)
               and isinstance(h["output"].get("quantity"), str)}
    for h in hypotheses:
        auxiliary = h.get("auxiliary", [])
        if isinstance(auxiliary, list):
            for text in auxiliary:
                try:
                    outputs.add(equation(text)[0])
                except ValueError:
                    pass
    known = set(variables) | outputs | set(CONSTANTS)
    errors = []
    for i, relation in enumerate(hypotheses, 1):
        where = f"hypothesis {i}"
        unknown = set(relation) - FIELDS
        if unknown:
            errors.append(f"{where}: unknown fields {sorted(unknown)}")
        if not isinstance(relation.get("law"), str) or not relation["law"].strip():
            errors.append(f"{where}: 'law' must name the law in words")
        output = relation.get("output")
        if not (isinstance(output, dict) and isinstance(output.get("quantity"), str) and "unit" in output):
            errors.append(f"{where}: 'output' must be {{'quantity': name, 'unit': unit}}")
        elif not NAME.match(output["quantity"]):
            errors.append(f"{where}: output quantity {output['quantity']!r} is not a valid name")
        elif output["quantity"] in variables and unit_text(output["unit"]) != unit_text(variables[output["quantity"]]["unit"]):
            errors.append(f"{where}: output {output['quantity']} must use the brief's unit "
                          f"{variables[output['quantity']]['unit']!r}")
        inputs = relation.get("inputs", {})
        if not isinstance(inputs, dict):
            errors.append(f"{where}: 'inputs' must be {{name: unit}}")
            inputs = {}
        for name, unit in inputs.items():
            if name in variables:
                if unit_text(unit) != unit_text(variables[name]["unit"]):
                    errors.append(f"{where}: input {name} must use the brief's unit {variables[name]['unit']!r}")
            elif name not in outputs:
                errors.append(f"{where}: input {name!r} is neither a variable of the brief nor the output of another "
                              "submitted relation")
        parameters = relation.get("parameters", {})
        if not isinstance(parameters, dict) or not all(
                isinstance(p, dict) and isinstance(p.get("value"), (int, float)) and not isinstance(p.get("value"), bool)
                and math.isfinite(p["value"]) and p.get("unit") is not None for p in parameters.values()):
            errors.append(f"{where}: 'parameters' must be {{name: {{'value': number, 'unit': unit}}}}")
            parameters = {}
        clash = set(parameters) & set(inputs)
        if clash:
            errors.append(f"{where}: {sorted(clash)} are both inputs and parameters")
        try:
            free = names(parse(relation.get("expression"))) - set(inputs) - set(parameters) - set(CONSTANTS)
            if free:
                errors.append(f"{where}: the expression uses {sorted(free)}, which are not declared as inputs or "
                              "parameters")
        except ValueError as exc:
            errors.append(f"{where}: {exc}")
        if "domain" in relation and not isinstance(relation["domain"], str):
            errors.append(f"{where}: 'domain' must be a string")
        auxiliary = relation.get("auxiliary", [])
        if not isinstance(auxiliary, list):
            errors.append(f"{where}: 'auxiliary' must be a list of equations such as ['u = m*v/(m + 0.04)']")
            auxiliary = []
        for j, text in enumerate(auxiliary, 1):
            try:
                _, tree = equation(text)
                free = names(tree) - known
                if free:
                    errors.append(f"{where}, auxiliary {j}: {sorted(free)} are neither variables of the brief nor "
                                  "outputs of submitted relations")
            except ValueError as exc:
                errors.append(f"{where}, auxiliary {j}: {exc}")
        evidence = relation.get("evidence", [])
        if not isinstance(evidence, list) or not all(isinstance(e, str) for e in evidence):
            errors.append(f"{where}: 'evidence' must be a list of experiment and image IDs such as "
                          "['exp_0003', 'img_0012']")
    return errors


class Relations:
    """The submitted hypotheses, their auxiliary equations and the brief's definitions of derived variables."""

    def __init__(self, hypotheses, brief):
        self.controls = {v["name"] for v in brief["variables"] if v.get("kind") == "control"}
        self.by_output = {}
        for index, h in enumerate(hypotheses):
            tree = parse(h["expression"])
            parameters = {k: v["value"] for k, v in h.get("parameters", {}).items()}
            self.by_output.setdefault(h["output"]["quantity"], []).append(
                {"kind": "hypothesis", "index": index, "tree": tree, "parameters": parameters})
        for index, h in enumerate(hypotheses):
            for j, text in enumerate(h.get("auxiliary") or []):
                output, tree = equation(text)
                self.by_output.setdefault(output, []).append(
                    {"kind": "auxiliary", "index": (index, j), "tree": tree, "parameters": {}})
        for variable in brief["variables"]:
            # eval_definition links a quantity for scoring only and is not rendered in the brief text.
            definition = variable.get("definition") or variable.get("eval_definition")
            if definition:
                tree = parse(definition)
                self.by_output.setdefault(variable["name"], []).append(
                    {"kind": "definition", "index": variable["name"], "tree": tree, "parameters": {}})

    def predict(self, quantity, point, prefer=None):
        # tries hypothesis `prefer` first, then the other relations in submission order, then the brief's definitions
        cache = {}
        remaining = MAX_RELATION_ATTEMPTS
        skipped = 0

        def value(name, stack):
            nonlocal remaining, skipped
            if name in point:
                return point[name], set()
            if name in cache:
                result, used = cache[name]
                if used.isdisjoint(stack):
                    return result, used
            skipped_at_entry = skipped
            candidates = self.by_output.get(name, ())
            def priority(r):
                if r["kind"] == "hypothesis" and r["index"] == prefer:
                    return 0
                if r["kind"] == "auxiliary" and r["index"][0] == prefer:
                    # An owned auxiliary can supply the test output. When resolving
                    # its inputs, use other submitted laws ahead of fallback equations.
                    return 2 if stack else 1
                if r["kind"] == "hypothesis":
                    return 1 if stack else 2
                return 3
            if prefer is not None and len(candidates) > 1:
                candidates = sorted(candidates, key=priority)
            for relation in candidates:
                if remaining == 0:
                    raise _PredictionLimitExceeded
                remaining -= 1
                key = (relation["kind"], relation["index"])
                if key in stack:
                    skipped += 1
                    continue
                used = {key}

                def resolve(input_name):
                    prediction, inputs_used = value(input_name, stack | {key})
                    if prediction is None and input_name not in self.controls:
                        raise KeyError(input_name)
                    used.update(inputs_used)
                    return prediction

                result = evaluate(relation["tree"], relation["parameters"], resolve)
                if result is not None:
                    # A skipped or failed candidate can resolve differently on another path.
                    if skipped == skipped_at_entry:
                        cache[name] = result, used
                    return result, used
                skipped += 1
            return None, set()

        try:
            return value(quantity, frozenset())
        except _PredictionLimitExceeded:
            return None, set()

    def run_test(self, test, prefer=None, *, points=None):
        if isinstance(prefer, tuple):
            first = self._run_test(test, prefer[0], prefer)
            if first[0]:
                return first
            for index in prefer[1:]:
                result = self._run_test(test, index, prefer)
                if result[0]:
                    return result
            return first
        return self._run_test(test, prefer, None if prefer is None else (prefer,), points)

    def _run_test(self, test, prefer, participants, points=None):
        # -> (passed, prediction, relations used); prediction None when the expressions cannot be evaluated there
        predictions, used, participates = [], set(), True
        for point in test["points"]:
            prediction, keys = self.predict(test["quantity"], point, prefer)
            if points is not None:
                points.append({"inputs": point, "prediction": prediction,
                               "primary": sorted(i for k, i in keys if k == "hypothesis"),
                               "auxiliary": sorted(i for k, i in keys if k == "auxiliary")})
            predictions.append(prediction)
            used.update(keys)
            participates &= participants is None or any(
                (kind == "hypothesis" and index in participants)
                or (kind == "auxiliary" and index[0] in participants) for kind, index in keys)
        if any(p is None for p in predictions):
            return False, None, used
        combine = test.get("combine", "value")
        try:
            prediction = {"value": lambda p: p[0], "ratio": lambda p: p[0] / p[1],
                          "difference": lambda p: p[0] - p[1]}[combine](predictions)
        except ZeroDivisionError:
            return False, None, used
        # Some fixtures quote a reading relative to an independent calibration.
        # Point predictions retain the quantity and units specified in the brief.
        if "reference_divisor" in test:
            prediction /= test["reference_divisor"]
        reference = test["reference"]
        tolerance = max(test.get("abs_tol", 0.0), test.get("rel_tol", 0.0) * abs(reference))
        return bool(participates and math.isfinite(prediction) and abs(prediction - reference) <= tolerance), prediction, used


def validate_suite(suite, laws, brief, *, finite_domains=None):
    """Pass the instance's finite-domain exceptions ({} for continuous domains) to check density."""
    if not isinstance(suite, dict) or set(suite) != set(laws):
        raise ValueError("Test suite must contain exactly the instance's active laws.")
    quantities = {v["name"] for v in brief["variables"]}
    controls = {v["name"] for v in brief["variables"] if v["kind"] == "control"}
    for law, groups in suite.items():
        if not isinstance(groups, dict) or set(groups) != {"dependence", "heldout"}:
            raise ValueError(f"{law} must have dependence and heldout groups.")
        seen = set()
        for kind, tests in groups.items():
            if not isinstance(tests, list) or not tests:
                raise ValueError(f"{law}: {kind} must be a nonempty list.")
            for test in tests:
                if not isinstance(test, dict):
                    raise ValueError(f"{law}: {kind} tests must be objects.")
                test_id = test.get("id")
                if not isinstance(test_id, str) or not test_id or test_id in seen:
                    raise ValueError(f"{law}: each test needs a unique ID.")
                seen.add(test_id)
                combine = test.get("combine", "value")
                arity = {"value": 1, "ratio": 2, "difference": 2}.get(combine)
                points = test.get("points")
                if (arity is None or (kind == "heldout" and combine != "value")
                        or not isinstance(points, list) or len(points) != arity
                        or not all(isinstance(point, dict) for point in points)):
                    raise ValueError(f"{law}/{test_id}: invalid {kind} comparison or number of points.")
                for index, point in enumerate(points, 1):
                    missing = controls.difference(point)
                    if missing:
                        raise ValueError(f"{law}/{test_id}: point {index} missing brief controls {sorted(missing)}.")
                if not isinstance(test.get("quantity"), str) or not test["quantity"]:
                    raise ValueError(f"{law}/{test_id}: missing quantity.")
                if test["quantity"] not in quantities:
                    raise ValueError(f"{law}/{test_id}: quantity {test['quantity']!r} is absent from the brief.")
                divisor = test.get("reference_divisor", 1)
                if type(divisor) not in (int, float) or not math.isfinite(divisor) or divisor <= 0:
                    raise ValueError(f"{law}/{test_id}: invalid reference_divisor.")
                for key in ("reference", "abs_tol", "rel_tol"):
                    number = test.get(key, 0.0 if key != "reference" else None)
                    if (type(number) not in (int, float) or not math.isfinite(number)
                            or (key != "reference" and number < 0)):
                        raise ValueError(f"{law}/{test_id}: invalid {key}.")
        if finite_domains is not None:
            counts = {"inside": 0, "outside": 0}
            conditions = []
            for test in groups["heldout"]:
                region = test.get("region")
                if region not in counts:
                    raise ValueError(f"{law}/{test['id']}: expected inside or outside region.")
                counts[region] += 1
                condition = (test["quantity"], test["points"][0])
                if condition in conditions:
                    raise ValueError(f"{law}/{test['id']}: duplicate held-out condition.")
                conditions.append(condition)
            expected = {"inside": 30, "outside": 30}
            if law in finite_domains:
                domain = finite_domains[law]
                reason = domain.get("reason")
                expected = {region: domain.get(region) for region in counts}
                if (not isinstance(reason, str) or not reason.strip()
                        or any(type(n) is not int or n < 0 for n in expected.values())
                        or sum(expected.values()) >= 60):
                    raise ValueError(f"{law}: document both counts and the reason for a smaller finite domain.")
            if counts != expected:
                raise ValueError(f"{law}: held-out region counts {counts}, expected {expected}.")
    return suite


DISCOVERY_CALL = ("Discover the available apparatus and measurement specifications through the laboratory interface. "
                  "Determine whether any laws in this scope differ from real-world science, and submit quantitative hypotheses "
                  "with supporting experimental observations. The number of active alien laws and the test conditions "
                  "are not disclosed.")
GROUPS = (("control", "Controls"), ("observable", "Observables"), ("derived", "Derived quantities"))


def brief_text(brief):
    # the brief as the agent reads it, in the task prompt and from lab.brief()
    lines = [f"Experiment: {brief['title']}.", brief["objective"].strip(), ""]
    for kind, heading in GROUPS:
        group = [v for v in brief["variables"] if v["kind"] == kind]
        if group:
            lines.append(f"{heading}:")
        for v in group:
            entry = f"- {v['name']} ({v['unit']})"
            if v.get("range"):
                entry += f", {v['range'][0]:g}-{v['range'][1]:g}"
            if v.get("choices"):
                entry += ", " + "/".join(map(str, v["choices"]))
            if v.get("meaning"):
                entry += f", {v['meaning']}"
            if v.get("definition"):
                entry += f"; {v['name']} = {v['definition']}"
            lines.append(entry)
    lines.append("Hypotheses use these names and units.")
    if brief.get("context"):
        lines += ["", brief["context"].strip()]
    return "\n".join(lines + ["", DISCOVERY_CALL])
