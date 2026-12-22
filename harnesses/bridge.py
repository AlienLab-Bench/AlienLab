"""Per-attempt MCP and fixed-upstream model sockets (outside both sandboxes)."""
from collections import Counter
import json
import re
from http.server import BaseHTTPRequestHandler
from socketserver import StreamRequestHandler, ThreadingUnixStreamServer
import subprocess
import threading
import time

import requests
from alienlab import agent


def append(path, entry):
    with path.open("a") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def objects(value):
    if isinstance(value, list):
        for item in value:
            yield from objects(item)
    elif isinstance(value, dict):
        yield value
        for item in value.values():
            yield from objects(item)


class Bridge:
    def __init__(self, tools, rounds, model, config):
        self.tools, self.limit, self.model = tools, rounds, model
        self.config = config
        # A self-hosted endpoint without a key file receives no Authorization header.
        self.key = None if not config.get("key_file") else config["key_file"].expanduser().read_text().strip()
        self.used = self.last_lab_step = 0
        self.exhausted = False
        self.lock = threading.Lock()
        self.api_lock = threading.Lock()
        self.usage = Counter()
        self.pending = []
        self.last_error = None
        self.provider_outcome = None
        self.log = tools.log / "agent.jsonl"

    def mcp(self, method, params):
        if method == "initialize":
            return {"protocolVersion": params["protocolVersion"], "capabilities": {"tools": {}},
                    "serverInfo": {"name": "alienlab", "version": "1"}}
        if method == "tools/list":
            return {"tools": [{"name": t["name"], "description": t["description"],
                               "inputSchema": t["input_schema"]} for t in agent.anthropic_tools()]}
        if method == "ping":
            return {}
        if method != "tools/call":
            raise KeyError(method)
        name, args = params["name"], params.get("arguments", {})
        with self.lock:
            images = []
            if self.used == self.last_lab_step or self.exhausted:
                output = "One lab tool call per model step. This call was not run."
            else:
                self.last_lab_step = self.used
                if name == "execute" and isinstance(args.get("code"), str):
                    output, images = self.tools.execute(args["code"])
                elif name == "view_image":
                    output, images = self.tools.view_image(args.get("image_ids"), record=False)
                else:
                    output = "Error: unknown tool or arguments."
            output += self.tools.remaining(self.limit - self.used)
            append(self.log, {"type": "tool", "round": self.used, "name": name,
                              "arguments": args, "output": output, "images": images})
            content = [{"type": "text", "text": output}]
            for label, data in self.tools.labeled_images(images):
                content.extend([{"type": "text", "text": label},
                                {"type": "image", "mimeType": "image/jpeg", "data": data}])
            self.pending.extend(images)
            return {"content": content}

    def delivered(self, body):
        # Match delivered images by label or JPEG content.
        if not self.pending:
            return
        shown, label = [], None
        for part in objects(body):
            text = part.get("text")
            if isinstance(text, str):
                ids = re.findall(r"(?:^|\n)(img_\d+)(?:, from |\s*$)", text)
                if ids:
                    label = ids[-1]
            data = part.get("image_url")
            if isinstance(data, dict):
                data = data.get("url")
            if part.get("type") == "base64":
                data = part.get("data")
            if isinstance(data, str):
                data = data.split(",", 1)[-1]
                match = next((i for i in self.pending if data == self.tools.jpeg[i]), None)
                shown.append(match or label)
                label = None
        recorded = [i for i in self.pending if i in shown]
        self.tools.record_views(recorded)
        append(self.log, {"type": "image_delivery", "requested": self.pending, "delivered": recorded})
        self.pending = [i for i in self.pending if i not in recorded]


class MCP(StreamRequestHandler):
    def handle(self):
        for line in self.rfile:
            req = json.loads(line)
            if "id" not in req:
                continue
            reply = {"jsonrpc": "2.0", "id": req["id"]}
            try:
                reply["result"] = self.server.bridge.mcp(req["method"], req.get("params", {}))
            except KeyError:
                reply["error"] = {"code": -32601, "message": "Method not found"}
            self.wfile.write(json.dumps(reply).encode() + b"\n")


class API(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        bridge = self.server.bridge
        path = self.path.split("?")[0]
        if path not in ("/v1/responses", "/v1/messages", "/v1/chat/completions", "/v1/responses/compact"):
            return self.send_error(404)
        data = self.rfile.read(int(self.headers.get("content-length", 0)))
        if self.headers.get("content-encoding") == "zstd":
            data = subprocess.run(["zstd", "-dq"], input=data, stdout=subprocess.PIPE, check=True).stdout
        body = json.loads(data)
        if body.get("model") != bridge.model:
            return self.send_error(403, "Unassigned model")
        with bridge.api_lock:
            if agent.read_attempt(bridge.tools.log / "attempt.json").get("status") == "committed":
                return self.send_error(403, "Attempt committed")
            if bridge.used >= bridge.limit:
                bridge.exhausted = True
                return self.send_error(403, "Attempt step limit")
            try:
                self.forward(bridge, path, body)
            except (BrokenPipeError, ConnectionResetError):
                pass
            except requests.RequestException as exc:
                bridge.last_error = type(exc).__name__
                append(bridge.log, {"type": "api_error", "error": bridge.last_error})
                self.send_error(502, bridge.last_error)

    def forward(self, b, path, body):
        cfg = b.config
        allowed = {"anthropic-version", "anthropic-beta", "openai-beta", "user-agent", "originator"}
        headers = {k: v for k, v in self.headers.items() if k.lower() in allowed}
        if path == "/v1/messages" and cfg.get("backend") == "anthropic":
            headers["x-api-key"] = b.key  # as the release Messages client
        elif b.key:
            headers["Authorization"] = "Bearer " + b.key
        headers.update(cfg.get("headers", {}))
        if cfg.get("extra"):
            body.update(cfg["extra"])
        effort = cfg["effort"]
        if path == "/v1/messages":
            body.setdefault("output_config", {})["effort"] = effort
            body["thinking"] = {"type": "adaptive"}
        elif path == "/v1/responses":
            body.setdefault("reasoning", {})["effort"] = effort
        url = cfg["origin"] + path.removeprefix("/v1")
        append(b.log, {"type": "request", "step": b.used + 1, "path": path, "model": body["model"],
                       "effort": effort, "num_tools": len(body.get("tools", [])), "time": time.time()})
        with requests.post(url, json=body, headers=headers, stream=True, allow_redirects=False,
                           timeout=agent.HTTP_TIMEOUT) as r:
            self.send_response(r.status_code)
            self.send_header("Content-Type", r.headers.get("content-type", "application/json"))
            self.end_headers()
            if not r.ok:
                detail = r.content.decode(errors="replace")
                if b.key:
                    detail = detail.replace(b.key, "[redacted]")
                b.last_error = f"HTTP {r.status_code}: {detail[:600]}"
                append(b.log, {"type": "api_error", "error": b.last_error})
                if r.status_code == 400 and "maximum context length" in detail:
                    # vLLM's full-context rejection ends the attempt as in the release runner.
                    b.provider_outcome, b.last_error = "budget_exhausted", "context"
                    append(b.log, {"type": "provider_stop", "outcome": b.provider_outcome, "reason": "context"})
                self.wfile.write(detail.encode())
                return
            b.used += 1
            b.last_error = b.provider_outcome = None
            b.delivered(body)
            history = body.get("input", body.get("messages", []))
            (b.tools.log / "messages.json").write_text(json.dumps(agent.stripped(history), ensure_ascii=False))
            usage = {}
            for line in r.iter_lines(chunk_size=4096):
                if not line.startswith(b"data: ") or line == b"data: [DONE]":
                    self.wfile.write(line + b"\n")
                    continue
                event = json.loads(line[6:])
                self.wfile.write(line + b"\n")
                source = event.get("response") or event.get("message") or event
                if event.get("type") == "response.incomplete":
                    reason = (source.get("incomplete_details") or {}).get("reason") or "incomplete"
                    kind, _ = agent.provider_stop(reason, reason).args
                    b.provider_outcome = "budget_exhausted" if kind == "context_exceeded" else kind
                    b.last_error = reason
                    append(b.log, {"type": "provider_stop", "outcome": b.provider_outcome, "reason": reason})
                if event.get("type") in {"error", "response.failed"} or event.get("error"):
                    error = source.get("error") or event.get("error") or {}
                    b.last_error = "Provider stream error: " + str(error.get("code") or error.get("type") or "unknown")
                    append(b.log, {"type": "api_error", "error": b.last_error})
                if source.get("usage"):
                    usage.update(source["usage"])
            backend = {"/v1/messages": "anthropic", "/v1/chat/completions": "openai"}.get(path, "responses")
            tokens = agent.normalized_usage(backend, usage)
            b.usage.update(tokens)
            append(b.log, {"type": "usage", "round": b.used, "usage": tokens})


def listen(private, bridge):
    servers = []
    for name, handler in (("lab", MCP), ("api", API)):
        server = ThreadingUnixStreamServer(str(private / (name + ".sock")), handler)
        server.daemon_threads = True
        server.bridge = bridge
        threading.Thread(target=server.serve_forever, daemon=True).start()
        servers.append(server)
    return servers
