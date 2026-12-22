"""The lab an attempt talks to: budgets, the trajectory log, lab.inspect and lab.commit_laws.

The instrument list is not given; the agent finds instruments in photos and looks them up with lab.inspect.
"""
from pathlib import Path
import inspect
import json
import re
import time
import traceback
import numpy as np
from .images import Img, Clip
from alienlab.hypotheses import brief_text, check

EXPLORE_HELP = (
    "This laboratory comes with no list of its instruments. Find out what it holds by looking at it.\n"
    "lab.camera.photo(): photograph the room.\n"
    "lab.inspect(name): name one thing you can see, in one word, such as a piece of equipment or a sample. Returns the "
    "operations of that instrument, lab.<instrument>.<verb>(...), with their documentation, views and arguments. "
    "Inspections are free.\n\n")
# words that appear in every docstring, so naming them finds nothing in particular
NOT_A_THING = set("the and for with from that this are was use used uses using can may not but all any each one two "
                  "into onto its only then than when will which while per you your".split())
SUBMIT_HELP = (
    "lab.help(): print this API. lab.brief(): return the investigation brief.\n"
    "lab.commit_laws(hypotheses): submit your hypotheses once and end the attempt (see the task for the "
    "format); a submission with format errors is refused with the errors listed, and the attempt goes on.\n"
    "Put each change in its primary expression and connect the controls to the measurements. Commit to one prediction "
    "where records overlap. Cite the experiment IDs and viewed images that distinguish a plausible alternative, "
    "with settings, differing predictions and observed readings. Equivalent discriminating experiments qualify.\n")


def help_text():
    return EXPLORE_HELP + SUBMIT_HELP + (
        "Images are available only through the view_image(image_ids) tool. Programs cannot read pixels or image files.\n"
        "Img: print it to get its image ID and any source experiment IDs. .zoom(x0, y0, x1, y1): re-render that pixel box of "
        "the image at its original pixel dimensions; the box is widened to the image's aspect "
        "ratio about its center (4:3 for camera photos), so zooms are not stretched.\n"
        "Clip: len(clip), .times (seconds), .frame(i), "
        ".sheet(n=12, box=None, indices=None), .strobe(i0=0, i1=None, step=1, box=None); i1 is exclusive. "
        "box=(x0, y0, x1, y1) in frame pixels shows only that part of every frame, at higher detail. "
        "indices optionally selects 1 to 12 frame numbers, in display order. "
        "Sheets keep each frame 4:3 and size the canvas to the grid without blank borders "
        "(12 frames: 1024 x 576).\n"
        "Img and Clip handles may be saved with pickle for reuse in later programs; they contain no pixels.\n"
        "Arguments travel as JSON: use numbers, strings, booleans, None, lists and dicts.\n"
        "Costs: each [observe] call (photo or recording) and each saved frame, sheet, strobe or zoom "
        "uses one image. Viewing an existing image again does not generate another image. Each [experiment] call uses one "
         "experiment, and [setup] and [measure] calls are free. Calls rejected for their arguments are not counted. When "
        "experiments or images run out, further calls of that kind are refused, but lab.commit_laws still works.")


class _Namespace:
    def __init__(self, lab, name):
        self._lab, self._name = lab, name

    def __getattr__(self, name):
        return _Namespace(self._lab, f"{self._name}.{name}")

    def __call__(self, *args, **kwargs):
        return self._lab._call(self._name, args, kwargs)


class LocalLab:
    def __init__(self, env, example, workdir, *, brief, start_program=True, log_dir=None, words=None):
        self._env, self._example = env, example
        self.workdir = Path(workdir).resolve()
        self.workdir.mkdir(parents=True, exist_ok=True)
        # images and logs stay outside the agent's directory
        self.log_dir = Path(log_dir).resolve() if log_dir else self.workdir
        (self.log_dir / "images").mkdir(parents=True, exist_ok=True)
        self._brief = brief
        self._brief_text = brief_text(brief)
        self._words = words or {}
        self._submit = "lab.commit_laws"
        self._ops = env.operations()
        self.counts = {"programs": 0, "experiments": 0, "images": 0, "inspections": 0}
        self.budget = brief["budget"]
        self.ended = False
        self.result = None
        self.events = []
        self._objects = []  # every Img and Clip handed out; id = position + 1
        self.op_times, self.render_times = [], []
        self._image_index = 0
        if start_program:
            self.begin_program()

    def __getattr__(self, name):
        if name.startswith("_"):
            raise AttributeError(name)
        return _Namespace(self, name)

    def _next_image_index(self):
        self._image_index += 1
        return self._image_index

    def _log(self, name, args, kwargs, output, target=None, extra=None):
        if isinstance(output, Img):
            value = {"image_id": f"img_{output._id:04d}", "id": output._id}
        elif isinstance(output, Clip):
            value = {"clip": len(output), "times": output.times, "id": output._id}
        elif isinstance(output, np.ndarray):
            value = {"array": list(output.shape)}
        else:
            value = output
        event = {"program": self.counts["programs"], "op": name,
                 "args": list(args), "kwargs": kwargs, "return": value}
        if target is not None:
            event["target"] = target  # the Img or Clip this call was made on
        if isinstance(output, (Img, Clip)):
            event["source_experiment"] = output._source_experiment
            event["view"] = output._view
            if isinstance(output, Img):
                if not output._measurement_visible:
                    event["capture_source"] = output._source_experiment
                    event["source_experiment"] = None  # the crop cannot support a measurement for scoring
                event["box"] = output._box
                event["size"] = output._size
                if output._times is not None:
                    event["times"] = output._times
                if isinstance(output._snap, dict):
                    # A still can revisit an archived exposure after the live clock advances.
                    clock = {key: output._snap[key] for key in ("time_s", "time_h", "elapsed_min", "time")
                             if isinstance(output._snap.get(key), (int, float))}
                    if clock:
                        event["exposure"] = clock
        if name in self._ops and not (isinstance(value, str) and value.startswith("Error")):
            bound = inspect.signature(self._ops[name]).bind(*args, **kwargs)
            bound.apply_defaults()
            event["inputs"] = dict(bound.arguments)
        event.update(extra or {})
        self.events.append(event)
        with (self.log_dir / "trajectory.jsonl").open("a") as file:
            file.write(json.dumps(event, ensure_ascii=True, default=lambda value: value.tolist()) + "\n")
        return output

    def _available(self):
        if self.ended:
            return "Error: attempt has ended."
        return None

    def _end(self, result):
        progress = self._env.progress()
        if progress is not None:
            result["progress"] = [[stage, bool(reached)] for stage, reached in progress]
        result["counts"] = dict(self.counts)
        self.result, self.ended = result, True

    def _charge(self, category):
        # an exhausted budget refuses calls of that kind; the attempt goes on
        if category in self.budget and self.counts[category] >= self.budget[category]:
            return f"Error: no {category} left. {self._submit} still works."
        self.counts[category] += 1
        return None

    def begin_program(self):
        error = self._available() or self._charge("programs")
        return self._log("program.begin", [], {}, error or "Program connected.")

    def _accept(self, output):
        if isinstance(output, (Img, Clip)):
            output._id = len(self._objects) + 1
        if isinstance(output, Img):
            if output._lab is None:
                output._bind(self)
            output._save()
        elif isinstance(output, Clip):
            output._bind(self)
        if isinstance(output, (Img, Clip)):
            self._objects.append(output)
        return output

    def _run(self, name, args, kwargs, function, category=None, target=None):
        start = time.perf_counter()
        error = self._available()
        if error is None and category:
            error = self._charge(category)
        extra = None
        if error:
            output = error
        else:
            experiment = f"exp_{self.counts['experiments']:04d}" if category == "experiments" else None
            self._env.experiment_id = experiment
            try:
                try:
                    output = function()
                except (ValueError, TypeError) as exc:
                    if category:
                        self.counts[category] -= 1  # rejected arguments cost nothing
                    output = f"Error: {exc}"
                else:
                    if experiment:
                        extra = {"experiment": experiment}
                    if isinstance(output, (Img, Clip)) and experiment and output._source_experiment is None:
                        output._source_experiment = experiment
                    output = self._accept(output)
            except Exception:
                traceback.print_exc()
                if category:
                    self.counts[category] -= 1
                output, extra = "Error: internal lab error; the request was not completed.", None
            finally:
                self._env.experiment_id = None
        output = self._log(name, args, kwargs, output, target, extra)
        self.op_times.append(time.perf_counter() - start)
        return output

    def _call(self, name, args=(), kwargs=None):
        kwargs = kwargs or {}
        method = self._ops.get(name)
        if method is None:
            return self._log(name, args, kwargs, "Error: unknown operation. Use lab.help().")
        category = {"experiment": "experiments", "observe": "images"}.get(method.op_kind)
        return self._run(name, args, kwargs, lambda: method(*args, **kwargs), category)

    def _image_action(self, name, args, make, target=None):
        return self._run(name, args, {}, make, "images", target)

    def help(self):
        text = self._run("help", [], {}, help_text)
        print(text)

    def inspect(self, name=None):
        def look():
            # match the instrument name, then its explore.yaml words, then any word of its docstrings
            word = name.lower() if isinstance(name, str) else ""
            if not re.fullmatch(r"[a-z][a-z0-9]+", word) or word in NOT_A_THING:
                raise ValueError("Name one thing you can see, in one word.")
            def singular(token):
                return token[:-1] if len(token) > 3 and token.endswith("s") else token
            docs = {op: (method.__doc__ or "").lower() for op, method in self._ops.items()}
            names = {op: op.lower().split(".") + [w.lower() for w in self._words.get(op.split(".")[0], ())]
                     for op in docs}
            found = {op for op, tokens in names.items() if word in tokens}
            found = found or {op for op, tokens in names.items() if singular(word) in map(singular, tokens)}
            found = found or {op for op, doc in docs.items()
                              if singular(word) in map(singular, re.findall(r"[a-z][a-z0-9]+", doc))}
            instruments = {op.split(".")[0] for op in found}
            found = {op for op in docs if op.split(".")[0] in instruments}
            return self._env.api_doc(found) if found else f"Nothing here called {name}."
        return self._run("inspect", [name], {}, look, "inspections")

    def brief(self):
        return self._run("brief", [], {}, lambda: self._brief_text)

    def commit_laws(self, hypotheses=None):
        def commit():
            errors = check(hypotheses, self._brief)
            if errors:
                return "Error: the submission was not accepted; nothing was stored and the attempt goes on.\n- " + \
                    "\n- ".join(errors)
            self._end({"status": "committed", "hypotheses": hypotheses})
            return "Hypotheses committed. The attempt has ended."
        return self._run("commit_laws", [], {"hypotheses": hypotheses}, commit)

    def remaining(self):
        return {k: self.budget[k] - self.counts[k] for k in ("experiments", "images")}
