import base64
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
from types import SimpleNamespace
from unittest.mock import MagicMock, Mock

import pytest

from alienlab import agent, serve


@pytest.fixture
def attempt(tmp_path, monkeypatch):
    # Exercise the real server, client and bubblewrap entry point without a renderer or API.
    directory = tmp_path / "instance-label"
    directory.mkdir()
    (directory / "env.py").write_text(
        "from alienlab.core import Env\nclass Bench(Env):\n    id = 'bench'\n    def reset(self): pass\n")
    (directory / "examples.yaml").write_text("examples: [{id: bench/1, seed: 1, shifts: {}}]")
    (directory / "brief.yaml").write_text(
        "title: Bench\nobjective: Measure.\nvariables: []\nbudget: {rounds: 3, experiments: 2, images: 2}")
    out = tmp_path / "model-label" / "instance-label-1law-factual"
    monkeypatch.setattr(sys, "argv", ["agent", str(directory), "--backend", "responses", "--model", "model-label",
                                      "--out", str(out), "--base-url", "http://example.test", "--factual"])
    return out


def execute_call(code):
    return {"type": "function_call", "call_id": "call", "name": "execute", "arguments": json.dumps({"code": code})}


def test_blind_sandbox_and_corrected_submission(attempt, monkeypatch):
    probe = """from alienlab_client import lab
import os, socket
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
print(os.getcwd(), socket.gethostname(), lab.workdir)
print(dict(os.environ), sorted(os.listdir()), Path('/proc/1/cmdline').read_bytes())
print(Path('/proc/self/mountinfo').read_text())
print(lab.brief())
with redirect_stdout(StringIO()):
    result = lab.commit_laws(None)
assert 'hypotheses must be a list of dicts' in result
Path('saved').write_text('ok')
"""
    finish = """from alienlab_client import lab
from pathlib import Path
assert 'result' not in globals() and Path('saved').read_text() == 'ok'
lab.commit_laws([])
"""
    first = [{"type": "message", "content": [{"type": "output_text", "text": "Inspect the bench."}]}]
    extra = execute_call("raise RuntimeError('should be skipped')") | {"call_id": "extra"}
    replies = iter([first, [execute_call(probe), extra], [execute_call(finish)]])
    bodies = []

    def respond(url, body, headers, log):
        bodies.append(deepcopy(body))
        return {"status": "completed", "output": next(replies)}

    monkeypatch.setattr(agent, "post", respond)
    agent.main()
    result = json.loads((attempt / "result.json").read_text())
    assert (result["outcome"], result["rounds"]) == ("committed", 2)
    task = (attempt / "work/TASK.md").read_text()
    assert ("Every execute runs a new Python process, so each program must import the client again "
            "(`from alienlab_client import lab`) and redefine its variables, while files in the working directory "
            "and the laboratory state persist.") in task
    assert not (attempt / "work").is_symlink()
    events = [json.loads(s) for s in (attempt / "log/agent.jsonl").read_text().splitlines()]
    history = json.loads((attempt / "log/messages.json").read_text())
    request = json.loads((attempt / "log/request.json").read_text())
    assert request["fields"]["parallel_tool_calls"] is False
    assert request["fields"]["instructions"] == agent.SYSTEM
    assert request["fields"]["reasoning"] == {"effort": "xhigh"}
    assert request["image_encoder"]["quality"] == 92
    assert request["image_encoder"]["mode"] == "RGB"
    assert "Authorization" not in request["headers"]
    assert [request["fields"] | {"input": history[:e["history_end"]]} for e in events if e["type"] == "query"] == bodies
    assert any(agent.NUDGE in str(message) for message in bodies[1]["input"])
    assert any(e.get("skipped") for e in events)
    output = next(e["output"] for e in events if e["type"] == "tool")
    assert "Error: the submission was not accepted" in output
    assert "hypotheses must be a list of dicts" in output
    assert "[Remaining: 2 rounds" in output and "/lab lab /lab" in output
    assert " /var/tmp/lab-" in output and " /lab rw," in output
    assert all(label not in output for label in ("instance-label", "model-label", "1law-factual", "--factual"))


def test_malformed_success_saves_attempt(attempt, monkeypatch):
    malformed = agent.requests.Response()
    malformed.status_code = 200
    malformed._content = b"bad JSON"
    monkeypatch.setattr(agent.requests, "post", lambda *a, **kw: malformed)
    agent.main()
    result = json.loads((attempt / "result.json").read_text())
    assert (result["outcome"], result["rounds"], result["end_reason"]) == ("api_error", 0, "malformed_response")
    assert json.loads((attempt / "log/messages.json").read_text())[0]["role"] == "user"
    assert '"kind": "api_error"' in (attempt / "log/agent.jsonl").read_text()


def test_interrupted_shutdown_keeps_committed_attempt(attempt, tmp_path, monkeypatch):
    listener = MagicMock()
    connection = listener.__enter__.return_value.accept.return_value.__enter__.return_value
    request = json.dumps(["builtin", None, "commit_laws", [[]], {}]).encode()
    connection.recv_bytes.side_effect = [request, b"received", EOFError]
    monkeypatch.setattr(serve, "Listener", Mock(return_value=listener))
    monkeypatch.setattr(serve.signal, "signal", Mock())
    monkeypatch.chdir(tmp_path)

    log = attempt / "log"
    published = log / "attempt.json"
    write_text = Path.write_text

    def interrupt_second_write(path, content, **kwargs):
        if path.parent == log and path.stem == "attempt" and published.exists():
            # Simulate SIGTERM arriving after the shutdown write opens the file.
            path.open("w").close()
            raise SystemExit(0)
        return write_text(path, content, **kwargs)

    monkeypatch.setattr(Path, "write_text", interrupt_second_write)
    with pytest.raises(SystemExit):
        serve.serve(tmp_path / "instance-label", "1", tmp_path / "work", log, factual=True)
    record = json.loads(published.read_text())
    assert (record["status"], record["hypotheses"]) == ("committed", [])


@pytest.mark.parametrize("contents", [None, "", "null"], ids=["missing", "empty", "non-object"])
def test_unavailable_attempt_preserves_transcript(attempt, monkeypatch, contents):
    start_server = agent.subprocess.Popen
    path = attempt / "log/attempt.json"

    def spawn(*args, **kwargs):
        server = start_server(*args, **kwargs)
        wait = server.wait

        def finish(*args, **kwargs):
            code = wait(*args, **kwargs)
            if contents is None:
                path.unlink()
            else:
                path.write_text(contents)
            return code

        monkeypatch.setattr(server, "wait", finish)
        return server

    monkeypatch.setattr(agent.subprocess, "Popen", spawn)
    monkeypatch.setattr(agent.Tools, "execute", lambda *_: ("Measured.", []))
    monkeypatch.setattr(agent, "post", Mock(side_effect=[
        {"status": "completed", "output": [execute_call("print('Measured.')")]},
        {"status": "failed", "error": {"code": "server_error"}},
    ]))
    agent.main()
    result = json.loads((attempt / "result.json").read_text())
    assert (result["outcome"], result["rounds"], result["end_reason"]) == ("infra_error", 1, "attempt_unavailable")
    assert "Measured." in (attempt / "log/messages.json").read_text()
    assert "Measured." in (attempt / "log/agent.jsonl").read_text()
    assert (attempt / "work/TASK.md").is_file() and not (attempt / "work").is_symlink()


def test_startup_failure_has_request_settings_and_zero_queries(attempt, monkeypatch):
    monkeypatch.setattr(agent, "SERVER_STARTUP_TIMEOUT", 0)
    agent.main()
    assert json.loads((attempt / "result.json").read_text())["outcome"] == "infra_error"
    assert json.loads((attempt / "log/request.json").read_text())["fields"]["instructions"] == agent.SYSTEM
    assert (attempt / "log/agent.jsonl").read_text() == ""


@pytest.mark.parametrize(("backend", "reply", "outcome", "reason"), [
    ("responses", {"status": "failed", "error": {"code": "server_error"}}, "api_error", None),
    ("responses", {"status": "failed", "error": {"code": "context_length_exceeded"}}, "budget_exhausted", "context"),
    ("responses", {"status": "incomplete", "incomplete_details": {"reason": "max_output_tokens"}}, "api_error", None),
    ("responses", {"status": "incomplete", "incomplete_details": {"reason": "content_filter"}}, "refused", None),
    ("responses", {"status": "completed", "output": [execute_call("1"), {"type": "message", "content": [
        {"type": "refusal", "refusal": "declined"}]}]}, "refused", None),
    ("openai", {"choices": [{"finish_reason": "stop", "message": {"refusal": "declined"}}]}, "refused", None),
    ("openai", {"choices": [{"finish_reason": "content_filter", "message": {}}]}, "refused", None),
    ("openai", {"choices": []}, "api_error", "malformed_response"),
])
def test_openai_stops_before_dispatch(tmp_path, monkeypatch, backend, reply, outcome, reason):
    reply.setdefault("output", [execute_call("raise AssertionError")])
    log = tmp_path / "agent.jsonl"
    model = (agent.OpenAIResponses("url", "model", "key", "high", log) if backend == "responses"
             else agent.OpenAIChat("url", "model", "key", {"parallel_tool_calls": True, "temperature": 0.7}, log))
    post = Mock(return_value=reply)
    monkeypatch.setattr(agent, "post", post)
    assert agent.run_loop(model, None, model.start("system", "task"), 1, 100, log, None) == (outcome, 0, reason)
    body = post.call_args.args[1]
    assert body["parallel_tool_calls"] is False
    if backend == "openai":
        assert body["temperature"] == 0.7 and body["messages"][0]["content"] == "system"


@pytest.mark.parametrize(("stop", "ending"), [
    ("refusal", ("refused", 0, None)),
    ("model_context_window_exceeded", ("budget_exhausted", 0, "context")),
    ("max_tokens", ("api_error", 0, None)),
])
def test_anthropic_request_and_stops(tmp_path, monkeypatch, stop, ending):
    client = MagicMock(base_url="https://example.test")
    response = SimpleNamespace(stop_reason=stop, stop_details=None)
    client.messages.stream.return_value.__enter__.return_value.get_final_message.return_value = response
    monkeypatch.setitem(sys.modules, "anthropic", SimpleNamespace(Anthropic=Mock(return_value=client)))
    log = tmp_path / "agent.jsonl"
    model = agent.AnthropicMessages("model", "key", "high", log)
    messages = model.start("instructions", "task")
    assert agent.run_loop(model, None, messages, 1, 100, log, None) == ending
    assert client.messages.stream.call_args.kwargs == {
        "model": "model", "system": "instructions", "tools": agent.anthropic_tools(), "max_tokens": 64000,
        "thinking": {"type": "adaptive"}, "output_config": {"effort": "high"}, "cache_control": {"type": "ephemeral"},
        "tool_choice": {"type": "auto", "disable_parallel_tool_use": True}, "messages": messages}


@pytest.mark.parametrize(("code", "kind"), [("context_length_exceeded", "context_exceeded"),
                                           ("invalid_request_error", "api_error")])
def test_http_context_uses_structured_code(tmp_path, monkeypatch, code, kind):
    response = agent.requests.Response()
    response.status_code = 400
    response._content = json.dumps({"error": {"code": code, "message": "context field too long"}}).encode()
    monkeypatch.setattr(agent.requests, "post", lambda *a, **kw: response)
    with pytest.raises(agent.ProviderStop) as stop:
        agent.post("url", {}, {}, tmp_path / "agent.jsonl")
    assert stop.value.args[0] == kind


def test_no_final_retry_sleep(tmp_path, monkeypatch):
    send = Mock(side_effect=agent.TransportError("service unavailable"))
    sleep = Mock()
    monkeypatch.setattr(agent.time, "sleep", sleep)
    with pytest.raises(agent.ProviderStop) as stop:
        agent.request_with_retries(send, tmp_path / "agent.jsonl")
    assert stop.value.args == ("api_error", "service unavailable")
    assert send.call_count == 8
    assert [c.args[0] for c in sleep.call_args_list] == [15, 30, 60, 120, 240, 300, 300]


@pytest.mark.parametrize("during_backoff", [True, False])
def test_transport_deadline_is_retryable(tmp_path, monkeypatch, during_backoff):
    send = Mock(side_effect=[agent.TransportError("HTTP 503"), agent.WallTimeExpired()])
    monkeypatch.setattr(agent.time, "sleep", Mock(side_effect=agent.WallTimeExpired if during_backoff else None))
    log = tmp_path / "agent.jsonl"
    model = SimpleNamespace(query=lambda _: agent.request_with_retries(send, log))
    assert agent.run_loop(model, None, [], 1, 100, log, None) == ("infra_error", 0, "transport_deadline")


def test_image_log_hashes_wire_bytes_once_per_id(tmp_path):
    tools = agent.Tools(None, tmp_path, agent_log=tmp_path / "agent.jsonl")
    (tmp_path / "images").mkdir()
    agent.Image.new("RGBA", (24, 32), "green").save(tmp_path / "images/img_0001.png")
    (tmp_path / "trajectory.jsonl").write_text(json.dumps({"return": {"image_id": "img_0001"},
                                                          "source_experiment": "exp_0003"}) + "\n")
    model = agent.OpenAIResponses("url", "model", "key", "high", tmp_path / "agent.jsonl")
    parts = model.results([("call", "Images.", ["img_0001", "img_0001"])], tools)[1]["content"]
    jpeg = base64.b64decode(parts[1]["image_url"].split(",")[1])
    assert parts[1] == parts[3] and parts[0] == parts[2] == {"type": "input_text", "text": "img_0001, from exp_0003"}
    record = json.loads((tmp_path / "agent.jsonl").read_text())
    assert (record["id"], record["sha256"]) == ("img_0001", hashlib.sha256(jpeg).hexdigest())
    assert "base64" not in json.dumps(agent.stripped(parts))


@pytest.mark.parametrize("backend", [agent.OpenAIChat, agent.OpenAIResponses, agent.AnthropicMessages])
def test_view_labels_follow_the_requested_images(tmp_path, backend):
    images = tmp_path / "images"
    images.mkdir()
    events = []
    for i, source in enumerate([None, "exp_0007", ["exp_0003", None, "exp_0001"]], 1):
        image_id = f"img_{i:04d}"
        agent.Image.new("RGB", (8, 8), (80*i, 0, 0)).save(images / f"{image_id}.png")
        events.append({"return": {"image_id": image_id}, "source_experiment": source})
    (tmp_path / "trajectory.jsonl").write_text("".join(json.dumps(e) + "\n" for e in events))
    tools = agent.Tools(None, tmp_path)
    text, ids = tools.view_image(["img_0003", "img_0001", "img_0002", "img_0003"])
    parts = backend.results(None, [("call", text, ids)], tools)[-1]["content"]
    if backend is agent.AnthropicMessages:
        parts = parts[0]["content"][1:]
    assert [part["text"] for part in parts[::2]] == [
        "img_0003, from exp_0003, exp_0001", "img_0001", "img_0002, from exp_0007", "img_0003, from exp_0003, exp_0001"]
    for image_id, image in zip(ids, parts[1::2], strict=True):
        assert tools.image_data(image_id) in json.dumps(image)
