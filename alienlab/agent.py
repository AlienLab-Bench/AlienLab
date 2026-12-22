"""Minimal agent harness: one message history, two tools (execute, view_image), one tool call per response.

python -m alienlab.agent labs/<subject>/<lab> --example 1 --out runs/<model>/<lab>-1law --model M \
    [--backend openai|responses|anthropic|gemini] [--base-url URL] [--key-file F] [--effort xhigh] [--extra JSON]

Backends: openai = chat completions (vLLM and other OpenAI-compatible servers), responses = OpenAI Responses API,
anthropic = Claude Messages API. execute runs the program in bwrap with only the working directory and Python, no
network; it reaches the lab server through alienlab_client. The remaining budget is appended to every tool result.
Outcomes: committed; budget_exhausted (rounds, the wall-clock allowance of 360 s per round, or the model context run
out); refused (provider refusal, scored zero); api_error and infra_error are unscored.
"""
import argparse
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

from PIL import Image, features
import requests
import yaml
from alienlab.core.images import source_suffix
from alienlab.core.lab import help_text
from alienlab.core.loading import load_environment
from alienlab.hypotheses import brief_text

ROOT = Path(__file__).resolve().parents[1]
PYTHON_ENV = Path(sys.prefix)
MAX_VIEW_IMAGES = 16
PROGRAM_TIMEOUT = 120
REQUEST_GRACE = 30
SERVER_STARTUP_TIMEOUT = 165
SERVER_STOP_TIMEOUT = 5
ROUND_SECONDS = 360
HTTP_TIMEOUT = 1800
JPEG_OPTIONS = {"quality": 92}


SYSTEM = """You are a scientist working in a simulated laboratory. You act only through two tools: execute(code) runs a \
Python program that operates the laboratory, and view_image(image_ids) shows you images that your programs generated. \
In each response, briefly state your reasoning and call one tool."""

TASK = """# Investigation

{brief}

# Tools and limits

execute(code) runs a Python program: `from alienlab_client import lab`. The laboratory and the working directory persist \
between programs. Every execute runs a new Python process, so each program must import the client again \
(`from alienlab_client import lab`) and redefine its variables, while files in the working directory and the laboratory state persist.

view_image(image_ids) shows images. Print an Img to get its ID (for example `Img img_0012: side 1024x768`), then call \
view_image with up to 16 IDs; the images come back in that order. Programs cannot read pixels or image files.

The remaining experiments, images and rounds are reported after each round. Each execute or view_image call uses one \
round. Make one tool call per reply. When experiments or images run out, lab.commit_laws remains available. Running out of rounds ends the attempt without a submission.

# Submission

When you are confident, call lab.commit_laws(hypotheses) once, inside execute. It stores your hypotheses and ends the \
attempt; nothing can be changed afterwards. A submission with format errors is refused with the errors listed, and you \
can correct it. If you find no changes, submit an empty list. You choose how many hypotheses to submit. Each hypothesis is a dict:
- law: state the changed relation. Describe settings where it and a plausible alternative predict different outcomes, \
give those predictions and the readings you observed. Equivalent discriminating experiments qualify.
- inputs: {{name: unit}} of the variables it depends on: variables of the brief, with the brief's units, or the output \
of another submitted relation.
- output: {{"quantity": name, "unit": unit}}: a variable of the brief, or an intermediate quantity you name.
- expression: the output as an expression of the inputs, with numerical constants, in Python syntax: numbers, \
+ - * / **, exp, log, log10, sqrt, sin, cos, tan, asin, acos, atan, sinh, cosh, tanh, abs, min, max, floor, ceil, \
round, erf, pi, e, comparisons with `a if condition else b`, and literal mappings such as \
{{"red": 1.0, "blue": 2.0}}[color].
- parameters: {{name: {{"value": number, "unit": unit}}}} for constants the expression names (optional).
- domain: where it applies, in words (optional). Use a conditional in the expression for executable case distinctions.
- auxiliary: unchanged laws that connect the hypothesis to the variables of the brief, as equations such as \
"u = m*v/(m + 0.04)" (optional). Put the operative change in the primary expression.
- evidence: the IDs of the experiments (each accepted experiment prints its ID, such as exp_0003) and of the images you \
viewed that distinguish the explanations. List the decisive images first.
Connect the brief's controls to the measured quantities with executable expressions. Where hypotheses overlap, commit \
to one prediction. For each quantity we try primary expressions in submission order, then auxiliaries, then brief definitions.

Format example (the names and values are not from this laboratory):
lab.commit_laws([{{"law": "...", "inputs": {{"x": "m"}}, "output": {{"quantity": "delay", "unit": "s"}}, \
"expression": "2.0 * x", "auxiliary": ["reading_ms = 1000 * delay"], "evidence": ["exp_0002", "img_0005"]}}])

# Interface (`lab.help()` prints the same text)

```
{help}
```
"""

TOOLS = [
    {"type": "function", "function": {
        "name": "execute", "description": "Run a Python program in the persistent working directory. Use "
        "`from alienlab_client import lab`. Each call uses one round.",
        "parameters": {"type": "object", "properties": {"code": {"type": "string"}}, "required": ["code"]}}},
    {"type": "function", "function": {
        "name": "view_image", "description": "Look at laboratory images: pass the IDs printed by Img objects. Each "
        "call uses one round.",
        "parameters": {"type": "object", "properties": {"image_ids": {"type": "array", "items": {"type": "string"}}},
                       "required": ["image_ids"]}}}]
NUDGE = ("No tool was called. Call execute or view_image; to finish, submit your hypotheses with lab.commit_laws "
         "inside execute.")
RETRIES = 8


def program_command(work):
    # Mount the interpreter and OS libraries into an otherwise empty sandbox.
    command = ["bwrap", "--ro-bind", "/usr", "/usr", "--dev", "/dev", "--proc", "/proc",
               "--tmpfs", "/tmp", "--unshare-pid", "--unshare-net", "--unshare-ipc", "--unshare-uts",
               "--hostname", "lab", "--die-with-parent"]
    for directory in ("/lib", "/lib64", "/bin"):
        if Path(directory).is_symlink():
            command += ["--symlink", os.readlink(directory), directory]
        elif Path(directory).is_dir():
            command += ["--ro-bind", directory, directory]
    if not PYTHON_ENV.is_relative_to("/usr"):
        command += ["--ro-bind", str(PYTHON_ENV), str(PYTHON_ENV)]
    base = Path(sys._base_executable).parents[1]
    if base != PYTHON_ENV and not base.is_relative_to("/usr"):
        command += ["--ro-bind", str(base), str(base)]
    if site := os.environ.get("ALIENLAB_PROGRAM_SITE"):
        command += ["--ro-bind", str(Path(site).resolve()), "/program-site"]
    return command + ["--bind", str(work), "/lab", "--chdir", "/lab", sys.executable, "-"]


class WallTimeExpired(Exception):
    pass


class LabServerLost(Exception):
    pass


class ProviderStop(Exception):
    """A terminal provider signal, before tool dispatch."""

    def __init__(self, kind, detail, *, usage=None):
        super().__init__(kind, detail)
        self.usage = usage


class TransportError(Exception):
    """A failed request that can be retried with the same history."""


def provider_stop(code, detail, usage=None):
    if code in ("context_length_exceeded", "model_context_window_exceeded"):
        return ProviderStop("context_exceeded", detail, usage=usage)
    if code in ("refusal", "content_filter", "content_policy_violation"):
        return ProviderStop("refused", detail, usage=usage)
    return ProviderStop("api_error", detail, usage=usage)


def error_code(body):
    if isinstance(body, dict):
        error = body.get("error", body)
        if isinstance(error, dict):
            return error.get("code") or error.get("type")


class Tools:
    def __init__(self, work, log, *, agent_log=None):
        self.work, self.log, self.agent_log = work, log, agent_log
        self.jpeg = {}

    def execute(self, code):
        with (self.log / "programs.jsonl").open("a") as file:
            file.write(json.dumps({"time": time.time(), "code": code}) + "\n")
        env = {"HOME": "/lab", "PATH": "/usr/local/bin:/usr/bin:/bin", "LANG": "C.UTF-8",
               "ALIENLAB_WORKDIR": "/lab", "PYTHONPATH": "/program-site"}
        process = subprocess.Popen(program_command(self.work), env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT, text=True, start_new_session=True)
        try:
            output, _ = process.communicate(code, timeout=PROGRAM_TIMEOUT)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            output, _ = process.communicate(timeout=SERVER_STOP_TIMEOUT)
            pending = self.log / "request.pending"
            deadline = time.monotonic() + REQUEST_GRACE
            while pending.exists():
                if time.monotonic() >= deadline:
                    raise LabServerLost("server_unresponsive")
                time.sleep(0.1)
            output += ("\nProgram exceeded 120 seconds. Undelivered images are refunded. "
                       "A completed experiment is returned on the next lab connection as lab.recovered.")
        finally:
            if process.poll() is None:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait(timeout=SERVER_STOP_TIMEOUT)
        if len(output) > 20000:  # keep head and tail
            output = output[:10000] + f"\n[... {len(output) - 20000} characters omitted ...]\n" + output[-10000:]
        return (output or "(no output)") + ("" if process.returncode == 0 else f"\n(exit code {process.returncode})"), []

    def view_image(self, image_ids, *, record=True):
        if not isinstance(image_ids, list) or not image_ids:
            return 'Error: pass a list of image IDs such as ["img_0002"].', []
        unknown = [i for i in image_ids if not (isinstance(i, str) and re.fullmatch(r"img_\d+", i)
                                                and (self.log / "images" / f"{i}.png").is_file())]
        if unknown:
            return f'Error: unknown image IDs {unknown}. Pass a list of IDs such as ["img_0002"].', []
        if len(image_ids) > MAX_VIEW_IMAGES:
            return f"Error: one call can return at most {MAX_VIEW_IMAGES} images. Ask for fewer at a time.", []
        if record:
            self.record_views(image_ids)
        return f"Images {', '.join(image_ids)}.", list(image_ids)

    def record_views(self, image_ids):
        for image_id in image_ids:
            event = {"op": "view_image", "image_id": image_id, "time": time.time(), "return": "Image viewed."}
            for filename in ("views.jsonl", "trajectory.jsonl"):
                with (self.log / filename).open("a") as file:
                    file.write(json.dumps(event) + "\n")

    def remaining(self, rounds):
        left = json.loads((self.log / "remaining.json").read_text())
        return (f"\n\n[Remaining: {rounds} rounds, {left['experiments']} experiments, "
                f"{left['images']} images.]")

    def labeled_images(self, image_ids):
        if not image_ids:
            return
        sources = {}
        with (self.log / "trajectory.jsonl").open() as file:
            for line in file:
                event = json.loads(line)
                result = event["return"]
                if "source_experiment" in event and "image_id" in result:
                    sources[result["image_id"]] = event.get("capture_source", event["source_experiment"])
        for image_id in image_ids:
            yield image_id + source_suffix(sources[image_id]), self.image_data(image_id)

    def image_data(self, image_id):
        # every backend gets the same JPEG q92 at full resolution; PNGs would overflow request limits
        if image_id not in self.jpeg:
            buffer = io.BytesIO()
            path = self.log / "images" / f"{image_id}.png"
            with Image.open(path if path.exists() else path.with_suffix(".webp")) as image:
                image.convert("RGB").save(buffer, "JPEG", **JPEG_OPTIONS)
            encoded = buffer.getvalue()
            self.jpeg[image_id] = base64.b64encode(encoded).decode()
            if self.agent_log is not None:
                with self.agent_log.open("a") as file:
                    file.write(json.dumps({"type": "image", "id": image_id, "sha256": hashlib.sha256(encoded).hexdigest(),
                                           "time": time.time()}) + "\n")
        return self.jpeg[image_id]


def anthropic_tools():
    return [{"name": t["function"]["name"], "description": t["function"]["description"],
             "input_schema": t["function"]["parameters"]} for t in TOOLS]


def chat_usage(reply):
    usage = {k: v for k, v in (reply.get("usage") or {}).items() if k != "attribution"}
    for k in ("model", "provider", "system_fingerprint"):
        if reply.get(k):
            usage[k] = reply[k]
    if reply.get("model") == "deepseek-flash" and "prompt_cache_miss_tokens" in usage:
        # DeepSeek reports tokens but no charge. Published CNY rates per million tokens.
        # Weekday peak estimates use the standard tariff (public holidays are off-peak).
        tm = time.gmtime(reply["created"])
        peak = tm.tm_wday < 5 and (1 <= tm.tm_hour < 4 or 6 <= tm.tm_hour < 10)
        usage["estimated_cost_cny"] = (0.02 * usage["prompt_cache_hit_tokens"] + usage["prompt_cache_miss_tokens"]
                                       + 4 * usage["completion_tokens"]) * (2 if peak else 1) / 1_000_000
    return usage


class OpenAIChat:
    # tool messages carry text only, so images follow as a user message

    def __init__(self, base_url, model, key, extra, log):
        self.url, self.log = base_url.rstrip("/") + "/chat/completions", log
        self.fields = {"model": model, "tools": TOOLS, **extra, "parallel_tool_calls": False}
        self.headers = {"Content-Type": "application/json", "User-Agent": "alienlab-harness/1.0"}
        if key:
            self.headers["Authorization"] = f"Bearer {key}"

    def start(self, system, task):
        return [{"role": "system", "content": system}, {"role": "user", "content": task}]

    def query(self, messages):
        # -> (new messages, [(call id, tool, arguments)], usage, stop reason)
        data = post(self.url, {"messages": messages, **self.fields}, self.headers, self.log)
        choice = data["choices"][0]
        stop = choice["finish_reason"]
        usage = chat_usage(data)
        if choice["message"].get("refusal"):
            raise ProviderStop("refused", choice["message"]["refusal"], usage=usage)
        if stop not in ("stop", "tool_calls", "function_call"):
            raise provider_stop(stop, stop, usage)
        message = {k: v for k, v in choice["message"].items()
                   if k != "refusal" and v is not None and (v not in ([], "") or k == "reasoning_content")}
        message["role"] = "assistant"
        calls = [(call["id"], call["function"]["name"], arguments(call["function"].get("arguments")))
                 for call in message.get("tool_calls") or []]
        return [message], calls, usage, stop

    def results(self, results, tools):
        messages = [{"role": "tool", "tool_call_id": call_id,
                     "content": text + (" They are shown in the next message." if images else "")}
                    for call_id, text, images in results]
        shown = [i for _, _, images in results for i in images]
        if shown:
            messages.append({"role": "user", "content": [part for label, data in tools.labeled_images(shown) for part in (
                {"type": "text", "text": label},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{data}"}})]})
        return messages


class OpenAIResponses:
    # store=false; encrypted reasoning items are passed back as they came

    def __init__(self, base_url, model, key, effort, log):
        self.url, self.log = base_url.rstrip("/") + "/responses", log
        self.fields = {"model": model, "tools": [{"type": "function", **t["function"]} for t in TOOLS],
                       "reasoning": {"effort": effort}, "store": False, "include": ["reasoning.encrypted_content"],
                       "parallel_tool_calls": False}
        self.headers = {"Content-Type": "application/json", "User-Agent": "alienlab-harness/1.0",
                        "Authorization": f"Bearer {key}"}

    def start(self, system, task):
        self.fields["instructions"] = system
        return [{"role": "user", "content": task}]

    def query(self, messages):
        data = post(self.url, {**self.fields, "input": messages}, self.headers, self.log)
        status = data["status"]
        if status != "completed":
            code = error_code(data) or (data.get("incomplete_details") or {}).get("reason")
            raise provider_stop(code, f"{status}: {data.get('error') or code}")
        items = data["output"]
        if not isinstance(items, list):
            raise ValueError("output must be a list")
        for item in items:
            if item["type"] == "message":
                for part in item["content"]:
                    if part["type"] == "refusal":
                        raise ProviderStop("refused", part.get("refusal") or "refusal")
        calls = [(i["call_id"], i["name"], arguments(i.get("arguments"))) for i in items if i["type"] == "function_call"]
        usage = {k: v for k, v in (data.get("usage") or {}).items() if k != "attribution"}
        return items, calls, usage, status

    def results(self, results, tools):
        items = [{"type": "function_call_output", "call_id": call_id,
                  "output": text + (" They are shown in the next message." if images else "")}
                 for call_id, text, images in results]
        shown = [i for _, _, images in results for i in images]
        if shown:
            items.append({"role": "user", "content": [part for label, data in tools.labeled_images(shown) for part in (
                {"type": "input_text", "text": label},
                {"type": "input_image", "image_url": f"data:image/jpeg;base64,{data}"})]})
        return items


class AnthropicMessages:
    # adaptive thinking, thinking blocks passed back, prompt caching on the growing history

    def __init__(self, model, key, effort, log, base_url=None, headers=None):
        import anthropic
        self.anthropic, self.log = anthropic, log
        self.key = key
        self.client = anthropic.Anthropic(api_key=key, max_retries=0, timeout=HTTP_TIMEOUT,
                                         base_url=base_url, default_headers=headers)
        self.url, self.headers = str(self.client.base_url).rstrip("/") + "/v1/messages", headers or {}
        self.fields = {"model": model, "max_tokens": 64000, "tools": anthropic_tools(), "thinking": {"type": "adaptive"},
                       "output_config": {"effort": effort}, "cache_control": {"type": "ephemeral"},
                       "tool_choice": {"type": "auto", "disable_parallel_tool_use": True}}

    def start(self, system, task):
        self.fields["system"] = system
        return [{"role": "user", "content": task}]

    def query(self, messages):
        a = self.anthropic
        def detail(exc):
            return str(exc).replace(self.key, "[redacted]") if self.key else str(exc)

        def send():
            try:
                with self.client.messages.stream(messages=messages, **self.fields) as stream:
                    return stream.get_final_message()
            except a.BadRequestError as exc:
                raise provider_stop(error_code(exc.body), f"400: {detail(exc)}") from exc
            except (a.AuthenticationError, a.PermissionDeniedError, a.NotFoundError) as exc:
                raise ProviderStop("api_error", f"{exc.status_code}: {detail(exc)}") from exc
            except (a.RateLimitError, a.APIStatusError, a.APIConnectionError) as exc:
                raise TransportError(f"{type(exc).__name__}: {detail(exc)}") from exc

        response = request_with_retries(send, self.log)
        if response.stop_reason in ("refusal", "model_context_window_exceeded", "max_tokens"):
            usage = response.usage.model_dump(exclude_none=True) if getattr(response, "usage", None) else None
            raise provider_stop(response.stop_reason, str(response.stop_details or response.stop_reason), usage)
        message = {"role": "assistant", "content": [b.model_dump(exclude_none=True) for b in response.content]}
        calls = [(b.id, b.name, b.input if isinstance(b.input, dict) else None)
                 for b in response.content if b.type == "tool_use"]
        usage = response.usage.model_dump(exclude_none=True)
        return [message], calls, usage, response.stop_reason

    def results(self, results, tools):
        return [{"role": "user", "content": [
            {"type": "tool_result", "tool_use_id": call_id, "content": [{"type": "text", "text": text}] + [
                part for label, data in tools.labeled_images(images) for part in (
                    {"type": "text", "text": label}, {"type": "image", "source": {
                        "type": "base64", "media_type": "image/jpeg", "data": data}})]}
            for call_id, text, images in results]}]


class GeminiContent:
    def __init__(self, base_url, model, key, effort, log):
        self.url = f"{base_url.rstrip('/')}/models/{model}:generateContent"
        self.log = log
        self.headers = {"x-goog-api-key": key}
        self.fields = {"tools": [{"functionDeclarations": [t["function"] for t in TOOLS]}],
                       "generationConfig": {"thinkingConfig": {"thinkingLevel": effort.upper()}}}

    @staticmethod
    def user(text):
        return {"role": "user", "parts": [{"text": text}]}

    def start(self, system, task):
        self.fields["systemInstruction"] = {"parts": [{"text": system}]}
        return [self.user(task)]

    def query(self, messages):
        data = post(self.url, {**self.fields, "contents": messages}, self.headers, self.log)
        usage = data.get("usageMetadata") or {}
        blocked = data.get("promptFeedback", {}).get("blockReason")
        if blocked:
            raise ProviderStop("refused", blocked, usage=usage)
        candidate = data["candidates"][0]
        stop = candidate["finishReason"]
        if stop != "STOP":
            refused = {"SAFETY", "RECITATION", "BLOCKLIST", "PROHIBITED_CONTENT", "SPII", "IMAGE_SAFETY",
                       "IMAGE_PROHIBITED_CONTENT", "IMAGE_RECITATION", "MODEL_ARMOR"}
            raise ProviderStop("refused" if stop in refused else "api_error", stop, usage=usage)
        # Return the original content, including every thoughtSignature on its original part.
        message = candidate["content"]
        calls = [((call["name"], call.get("id")), call["name"], call.get("args", {}))
                 for part in message["parts"] if (call := part.get("functionCall"))]
        return [message], calls, usage, stop

    def results(self, results, tools):
        parts = []
        for (name, call_id), text, _ in results:
            response = {"name": name, "response": {"output": text}}
            if call_id is not None:
                response["id"] = call_id
            parts.append({"functionResponse": response})
        for _, _, images in results:
            for label, data in tools.labeled_images(images):
                parts.extend([{"text": label}, {"inlineData": {"mimeType": "image/jpeg", "data": data}}])
        return [{"role": "user", "parts": parts}]


def post(url, body, headers, log):
    credential = headers.get("x-goog-api-key") or headers.get("Authorization", "").removeprefix("Bearer ")
    def send():
        try:
            response = requests.post(url, json=body, headers=headers, timeout=HTTP_TIMEOUT)
        except requests.RequestException as exc:
            detail = str(exc).replace(credential, "[redacted]") if credential else str(exc)
            raise TransportError(f"{type(exc).__name__}: {detail}") from exc
        if response.ok:
            return response.json()
        detail = response.text.replace(credential, "[redacted]") if credential else response.text
        error = f"HTTP {response.status_code}: {detail[:1000]}"
        if response.status_code in (400, 401, 403, 404):
            try:
                body_error = response.json()
                code = error_code(body_error)
                if ("x-goog-api-key" in headers and body_error.get("error", {}).get("status") == "INVALID_ARGUMENT"
                        and re.search(r"input token count.*exceeds the maximum", detail, re.I)):
                    code = "context_length_exceeded"
            except ValueError:
                code = None
            raise provider_stop(code, error)
        raise TransportError(error)

    return request_with_retries(send, log)


def request_with_retries(send, log):
    error = None
    try:
        for attempt in range(1, RETRIES + 1):
            try:
                return send()
            except TransportError as exc:
                error = str(exc)
            with log.open("a") as file:
                file.write(json.dumps({"type": "retry", "attempt": attempt, "error": error, "time": time.time()}) + "\n")
            if attempt < RETRIES:
                time.sleep(min(15 * 2 ** (attempt - 1), 300))
    except WallTimeExpired:
        if error is not None:
            raise ProviderStop("infra_error", "transport_deadline")
        raise
    raise ProviderStop("api_error", error)


def arguments(text):
    try:
        return json.loads(text or "{}")
    except json.JSONDecodeError:
        return None


def stripped(value):
    # drop base64 image data before logging
    if isinstance(value, dict):
        if "inlineData" in value:
            return {"inlineData": {"mimeType": "image/jpeg", "data": "<jpeg>"}}
        if (value.get("type") == "base64" or str(value.get("url", "")).startswith("data:")
                or str(value.get("image_url", "")).startswith("data:")):
            return {"type": "image", "data": "<jpeg>"}
        return {k: stripped(v) for k, v in value.items()}
    if isinstance(value, list):
        return [stripped(v) for v in value]
    return value


def read_attempt(path):
    try:
        attempt = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if isinstance(attempt, dict) and attempt.get("status") in ("committed", "unfinished"):
        return attempt
    return {}


def run_loop(model, tools, messages, rounds, wall_limit, agent_log, committed):
    """-> (outcome, rounds used, reason). Each dispatched tool call uses one round."""
    used, started = 0, time.monotonic()

    def write(entry):
        with agent_log.open("a") as file:
            file.write(json.dumps({**stripped(entry), "time": time.time()}, ensure_ascii=False) + "\n")
    while True:
        if used >= rounds:
            return "budget_exhausted", used, "rounds"
        if time.monotonic() - started > wall_limit:  # counts as running out of rounds
            return "budget_exhausted", used, "wall_time"
        write({"type": "query", "history_end": len(messages)})
        try:
            items, calls, usage, stop = model.query(messages)
        except ProviderStop as exc:
            kind, detail = exc.args
            write({"type": "error", "kind": kind, "detail": detail, **({"usage": exc.usage} if exc.usage else {})})
            if kind == "context_exceeded":
                return "budget_exhausted", used, "context"
            return kind, used, detail if kind == "infra_error" else None
        except (WallTimeExpired, LabServerLost):
            raise
        except Exception as exc:  # e.g. invalid JSON, missing choices, malformed streaming response
            write({"type": "error", "kind": "api_error", "detail": f"{type(exc).__name__}: {exc}"})
            return "api_error", used, "malformed_response"
        messages.extend(items)
        write({"type": "response", "message": items, "usage": usage, "stop_reason": stop,
               "round": used + 1 if calls else None})
        if not calls:
            nudge = NUDGE + tools.remaining(rounds - used)
            messages.append(model.user(nudge) if isinstance(model, GeminiContent) else {"role": "user", "content": nudge})
            continue
        used += 1
        results = []
        for number, (call_id, name, arguments) in enumerate(calls):
            if number:  # one call per reply; extra calls get an error
                results.append((call_id, "Error: one tool call per response; this call was not run.", []))
                write({"type": "tool", "name": name, "skipped": True})
                continue
            if not isinstance(arguments, dict):
                output, shown = "Error: the tool arguments are not valid JSON.", []
            elif name == "execute" and isinstance(arguments.get("code"), str):
                output, shown = tools.execute(arguments["code"])
            elif name == "view_image":
                output, shown = tools.view_image(arguments.get("image_ids"))
            else:
                output, shown = f"Error: unknown tool or arguments: {name}.", []
            output = output.rstrip("\n") + tools.remaining(rounds - used)
            results.append((call_id, output, shown))
            write({"type": "tool", "name": name, "arguments": arguments, "output": output, "images": shown})
        messages.extend(model.results(results, tools))
        if committed():
            return "committed", used, None


def normalized_usage(backend, turn):
    # All input includes cache hits/writes. All output includes reasoning when reported.
    counts = {k: v for k, v in turn.items() if type(v) in (int, float)}
    if backend == "openai":
        counts.update(input_tokens=turn.get("prompt_tokens"), output_tokens=turn.get("completion_tokens"),
                      cached_input_tokens=(turn.get("prompt_tokens_details") or {}).get("cached_tokens", turn.get("prompt_cache_hit_tokens")),
                      reasoning_tokens=(turn.get("completion_tokens_details") or {}).get("reasoning_tokens"))
    elif backend == "anthropic":
        if "input_tokens" in turn:
            counts["input_tokens"] += (turn.get("cache_creation_input_tokens") or 0) + (turn.get("cache_read_input_tokens") or 0)
        counts.update(cached_input_tokens=turn.get("cache_read_input_tokens"),
                      reasoning_tokens=(turn.get("output_tokens_details") or {}).get("thinking_tokens"))
    elif backend == "gemini":
        counts.update(input_tokens=turn.get("promptTokenCount"),
                      cached_input_tokens=turn.get("cachedContentTokenCount", 0) if "promptTokenCount" in turn else None,
                      reasoning_tokens=turn.get("thoughtsTokenCount"))
        if "candidatesTokenCount" in turn:
            counts["output_tokens"] = turn["candidatesTokenCount"] + turn.get("thoughtsTokenCount", 0)
    else:
        counts.update(cached_input_tokens=(turn.get("input_tokens_details") or {}).get("cached_tokens"),
                      reasoning_tokens=(turn.get("output_tokens_details") or {}).get("reasoning_tokens"))
    return {k: v for k, v in counts.items() if v is not None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--example", default="1")
    parser.add_argument("--factual", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--work-root", type=Path, default=Path("/var/tmp"),
                        help="Neutral backing directory outside labeled run paths")
    parser.add_argument("--model", required=True)
    parser.add_argument("--backend", choices=["openai", "responses", "anthropic", "gemini"], default="openai")
    parser.add_argument("--base-url", help="API base URL (for Anthropic omit /v1)")
    parser.add_argument("--effort", default="xhigh", help="Provider reasoning effort")
    parser.add_argument("--key-file", type=Path)
    parser.add_argument("--extra", default="{}", help="JSON added to every request body, e.g. sampling settings")
    parser.add_argument("--headers", default="{}", help="JSON object of non-secret request headers")
    parser.add_argument("--round-seconds", type=int, default=ROUND_SECONDS, help="wall-clock limit is rounds x this")
    args = parser.parse_args()
    args.base_url = args.base_url or os.environ.get("ALIENLAB_BASE_URL") or {
        "anthropic": "https://api.anthropic.com",
        "gemini": "https://generativelanguage.googleapis.com/v1beta",
    }.get(args.backend, "https://api.openai.com/v1")
    directory = args.directory.resolve()
    cls, examples = load_environment(directory)
    example = next(e for e in examples if e["id"].split("/")[-1] == args.example)
    out = args.out.resolve()
    log = out / "log"
    log.mkdir(parents=True)
    work = Path(tempfile.mkdtemp(dir=args.work_root.resolve(), prefix="lab-"))
    # Keep interrupted work reachable from the archive as well.
    (out / "work").symlink_to(work, target_is_directory=True)
    print(f"Sandbox work directory: {work} -> /lab", flush=True)
    shutil.copyfile(ROOT / "alienlab/alienlab_client.py", work / "alienlab_client.py")
    brief = yaml.safe_load((directory / "brief.yaml").read_text())
    task = TASK.format(brief=brief_text(brief), help=help_text())
    (work / "TASK.md").write_text(task)

    key = args.key_file.read_text().strip() if args.key_file else None
    headers = json.loads(args.headers)
    extra = json.loads(args.extra)
    agent_log = log / "agent.jsonl"
    if args.backend == "anthropic":
        model = AnthropicMessages(args.model, key, args.effort, agent_log, args.base_url, headers)
    elif args.backend == "responses":
        model = OpenAIResponses(args.base_url, args.model, key, args.effort, agent_log)
    elif args.backend == "gemini":
        model = GeminiContent(args.base_url, args.model, key, args.effort, agent_log)
    else:
        model = OpenAIChat(args.base_url, args.model, key, extra, agent_log)
    if args.backend in ("responses", "anthropic", "gemini"):
        model.fields.update(extra)
    model.headers.update(headers)

    messages = model.start(SYSTEM, task)
    request = {"backend": args.backend, "url": model.url, "fields": model.fields,
               "history_field": {"responses": "input", "gemini": "contents"}.get(args.backend, "messages"),
               "headers": {k: v for k, v in model.headers.items() if k.lower() not in ("authorization", "x-goog-api-key", "x-api-key")},
               "timeout_seconds": HTTP_TIMEOUT, "max_tries": RETRIES,
               "image_encoder": {"format": "JPEG", "mode": "RGB", "size": "native", **JPEG_OPTIONS,
                                 "pillow": Image.__version__, "libjpeg": features.version_codec("jpg"),
                                 "libjpeg_turbo": features.version_feature("libjpeg_turbo")}}
    if args.backend == "openai":
        request["system"] = SYSTEM  # sent as the first history message
    if args.backend == "anthropic":
        request.update(stream=True, sdk_max_retries=0, sdk_version=model.anthropic.__version__)
    (log / "request.json").write_text(json.dumps(request, ensure_ascii=False, indent=2) + "\n")

    server_log = open(log / "server.log", "w")
    server = subprocess.Popen([sys.executable, "-m", "alienlab.serve", str(directory), "--example", args.example,
                               "--workdir", str(work), "--log-dir", str(log),
                               *(["--factual"] if args.factual else [])],
                              cwd=ROOT, stdout=server_log, stderr=subprocess.STDOUT)
    rounds = brief["budget"]["rounds"]
    wall_limit = rounds * args.round_seconds
    (log / "agent.jsonl").touch()
    attempt_path = log / "attempt.json"
    started = time.monotonic()

    def committed():
        return read_attempt(attempt_path).get("status") == "committed"

    def watch(*_):
        if server.poll() is not None and not committed():
            raise LabServerLost("server_exited")
        left = wall_limit - (time.monotonic() - started)
        if left <= 0:
            raise WallTimeExpired
        signal.setitimer(signal.ITIMER_REAL, min(1, left))

    signal.signal(signal.SIGALRM, watch)
    try:
        while "Ready: " not in (log / "server.log").read_text():
            if server.poll() is not None:
                raise LabServerLost("server_startup_exit")
            if time.monotonic() - started >= SERVER_STARTUP_TIMEOUT:
                raise LabServerLost("server_startup_timeout")
            time.sleep(0.2)
        started = time.monotonic()
        signal.setitimer(signal.ITIMER_REAL, min(1, wall_limit))
        agent_log = log / "agent.jsonl"
        outcome, used, reason = run_loop(model, Tools(work, log, agent_log=agent_log), messages, rounds, wall_limit,
                                         agent_log, committed)
    except (WallTimeExpired, LabServerLost, subprocess.TimeoutExpired) as exc:
        used = sum(json.loads(line).get("round") is not None
                   for line in (log / "agent.jsonl").read_text().splitlines())
        if isinstance(exc, WallTimeExpired):
            outcome, reason = "budget_exhausted", "wall_time"
        elif isinstance(exc, LabServerLost):
            outcome, reason = "infra_error", str(exc)
        else:
            outcome, reason = "infra_error", "program_shutdown_timeout"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        wall = time.monotonic() - started
        server_exited = server.poll() is not None
        server_stuck = False
        try:
            if not server_exited:
                server.terminate()
            server.wait(timeout=SERVER_STOP_TIMEOUT)
        except subprocess.TimeoutExpired:
            server_stuck = True
            server.kill()
            try:
                server.wait(timeout=SERVER_STOP_TIMEOUT)
            except subprocess.TimeoutExpired:
                pass
        finally:
            server_log.close()
    (log / "messages.json").write_text(json.dumps(stripped(messages), ensure_ascii=False, indent=1))
    attempt = read_attempt(attempt_path)
    if attempt.get("status") == "committed":
        outcome, reason = "committed", None
    elif outcome != "infra_error":
        if server_stuck:
            outcome, reason = "infra_error", "server_shutdown_timeout"
        elif not attempt:
            outcome, reason = "infra_error", "attempt_unavailable"
        elif server_exited or outcome == "committed":
            outcome, reason = "infra_error", "server_exited"
    usage = {}
    cache = {"turns": 0, "turns_with_usage": 0, "input_tokens": 0, "cached_input_tokens": 0}
    responses = 0
    for line in (log / "agent.jsonl").read_text().splitlines():
        entry = json.loads(line)
        if "usage" not in entry:
            continue
        responses += 1
        turn = normalized_usage(args.backend, entry["usage"])
        for k, v in turn.items():
            usage[k] = usage.get(k, 0) + v
        if responses > 1:
            cache["turns"] += 1
            if "input_tokens" in turn and "cached_input_tokens" in turn:
                cache["turns_with_usage"] += 1
                cache["input_tokens"] += turn["input_tokens"]
                cache["cached_input_tokens"] += turn["cached_input_tokens"]
    viewed = [json.loads(line)["image_id"] for line in (log / "views.jsonl").read_text().splitlines()] \
        if (log / "views.jsonl").exists() else []
    result = {"env": cls.id, "example": example["id"], "directory": os.path.relpath(args.directory.absolute(), ROOT),
              "factual": args.factual, "harness": "minimal", "protocol": "discovery", "model": args.model, "backend": args.backend,
              "base_url": args.base_url, "settings": extra if args.backend == "openai" else {"effort": args.effort, **extra},
              "outcome": outcome, "end_reason": reason, "rounds": used,
              "counts": attempt.get("counts"), "hypotheses": attempt.get("hypotheses"), "images_viewed": len(viewed),
              "distinct_images_viewed": len(set(viewed)), "tokens": usage, "wall_seconds": round(wall, 1)}
    result["prompt_cache"] = cache
    (out / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    (out / "work").unlink()
    shutil.move(str(work), out / "work")
    print(json.dumps({k: result[k] for k in ("env", "example", "model", "outcome", "rounds", "wall_seconds")}))


if __name__ == "__main__":
    main()
