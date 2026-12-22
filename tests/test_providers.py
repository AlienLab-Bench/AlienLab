import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from types import SimpleNamespace

import pytest

from alienlab import agent


@pytest.fixture
def endpoint():
    received, replies = [], []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            received.append((self.path, self.headers, body))
            status, payload = replies.pop(0)
            stream = isinstance(payload, str)
            data = payload.encode() if stream else json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Type", "text/event-stream" if stream else "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *args):
            pass

    with ThreadingHTTPServer(("localhost", 0), Handler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://localhost:{server.server_port}", received, replies
        finally:
            server.shutdown()
            thread.join()


image_tools = SimpleNamespace(labeled_images=lambda ids: [(i, "anBn") for i in ids])


def test_chat_tool_reasoning_and_image_replay(endpoint, tmp_path):
    url, received, replies = endpoint
    extra = {"thinking": {"type": "enabled"}, "reasoning_effort": "max", "max_tokens": 32768}
    reasoning = {"reasoning_content": "prior state"}
    metadata = {"model": "deepseek-flash", "created": 1796536034, "system_fingerprint": "server-version",
                "usage": {"prompt_cache_hit_tokens": 100, "prompt_cache_miss_tokens": 20, "completion_tokens": 50}}
    model = agent.OpenAIChat(url, metadata["model"], "test-key", extra, tmp_path / "agent")
    call = {"id": "c", "type": "function", "function": {"name": "view_image", "arguments": '{"image_ids":["i"]}'}}
    replies.append((200, {**metadata, "choices": [{"message": {**reasoning, "tool_calls": [call]},
                                                   "finish_reason": "tool_calls"}]}))
    messages = model.start("system", "task")
    items, calls, usage, _ = model.query(messages)
    assert calls == [("c", "view_image", {"image_ids": ["i"]})]
    assert usage["model"] == metadata["model"]
    assert usage["system_fingerprint"] == "server-version"
    assert usage["estimated_cost_cny"] == pytest.approx(.000222)
    assert agent.normalized_usage("openai", usage)["cached_input_tokens"] == 100
    messages.extend(items + model.results([("c", "image", ["i"])], image_tools))
    replies.append((200, {"choices": [{"message": {"content": "done"}, "finish_reason": "stop"}]}))
    model.query(messages)
    path, headers, body = received[1]
    assert path == "/chat/completions" and headers["Authorization"] == "Bearer test-key"
    assert body["messages"][2] == {**reasoning, "role": "assistant", "tool_calls": [call]}
    assert body["messages"][3]["tool_call_id"] == "c"
    assert body["messages"][4]["content"][1]["image_url"]["url"] == "data:image/jpeg;base64,anBn"
    assert body["tools"] == agent.TOOLS and all(body[k] == v for k, v in extra.items())
    assert body.get("parallel_tool_calls") is False


def test_gemini_signed_calls_results_retry_and_stop(endpoint, monkeypatch, tmp_path):
    url, received, replies = endpoint
    model = agent.GeminiContent(url, "gemini-test-high", "test-key", "high", tmp_path / "agent")
    messages = model.start("instructions", "task")
    signed = {"role": "model", "parts": [
        {"text": "thought", "thought": True, "thoughtSignature": "signed-text"},
        {"functionCall": {"id": "c", "name": "view_image", "args": {"image_ids": ["i"]}}, "thoughtSignature": "signed-call"},
        {"functionCall": {"id": "d", "name": "execute", "args": {"code": "unused"}}}]}
    usage = {"promptTokenCount": 12, "cachedContentTokenCount": 8, "candidatesTokenCount": 9, "thoughtsTokenCount": 5}
    replies.extend([(503, {"error": "busy"}), (200, {"candidates": [{"content": signed, "finishReason": "STOP"}],
                                                      "usageMetadata": usage}),
                    (200, {"promptFeedback": {"blockReason": "SAFETY"}, "usageMetadata": usage})])
    monkeypatch.setattr(agent.time, "sleep", lambda _: None)
    tools = SimpleNamespace(view_image=lambda ids: ("image", ids), labeled_images=image_tools.labeled_images,
                            remaining=lambda _: "")
    assert agent.run_loop(model, tools, messages, 2, 100, model.log, lambda: False) == ("refused", 1, None)
    path, headers, body = received[-1]
    assert path == "/models/gemini-test-high:generateContent" and headers["x-goog-api-key"] == "test-key"
    assert received[0][2] == received[1][2]
    assert body["generationConfig"]["thinkingConfig"]["thinkingLevel"] == "HIGH"
    assert body["systemInstruction"] == {"parts": [{"text": "instructions"}]}
    assert body["tools"] == [{"functionDeclarations": [t["function"] for t in agent.TOOLS]}]
    assert body["contents"][1] == signed
    parts = body["contents"][2]["parts"]
    assert parts[0]["functionResponse"] == {"id": "c", "name": "view_image", "response": {"output": "image"}}
    assert parts[1]["functionResponse"]["id"] == "d" and "not run" in parts[1]["functionResponse"]["response"]["output"]
    assert parts[2:] == [{"text": "i"}, {"inlineData": {"mimeType": "image/jpeg", "data": "anBn"}}]
    assert agent.normalized_usage("gemini", {"promptTokenCount": 30})["cached_input_tokens"] == 0
    counts = agent.normalized_usage("gemini", usage)
    assert [counts[k] for k in ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_tokens")] == [12, 8, 14, 5]
    replies.append((400, {"error": {"status": "INVALID_ARGUMENT",
                                   "message": "input token count 50000 exceeds the maximum"}}))
    with pytest.raises(agent.ProviderStop, match="context_exceeded"):
        model.query(messages)


def test_claude_service_stream_and_cache(endpoint, tmp_path):
    pytest.importorskip("anthropic")
    url, received, replies = endpoint
    model = agent.AnthropicMessages("claude-test", "test-key", "xhigh", tmp_path / "agent", url, {"X-Test": "1"})
    msg = {"type": "message", "id": "m", "model": "claude-test", "role": "assistant", "content": [],
           "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 4, "cache_read_input_tokens": 6,
                                                                 "cache_creation_input_tokens": 2, "output_tokens": 0}}
    events = [
        {"type": "message_start", "message": msg},
        {"type": "content_block_start", "index": 0, "content_block": {"type": "thinking", "thinking": "", "signature": ""}},
        {"type": "content_block_delta", "index": 0, "delta": {"type": "signature_delta", "signature": "signed"}},
        {"type": "content_block_stop", "index": 0},
        {"type": "content_block_start", "index": 1, "content_block": {"type": "tool_use", "id": "c", "name": "view_image", "input": {}}},
        {"type": "content_block_delta", "index": 1, "delta": {"type": "input_json_delta", "partial_json": '{"image_ids":["i"]}'}},
        {"type": "content_block_stop", "index": 1},
        {"type": "message_delta", "delta": {"stop_reason": "tool_use", "stop_sequence": None}, "usage": {"output_tokens": 7}},
        {"type": "message_stop"}]
    stream = "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in events)
    replies.extend([(200, stream), (200, stream)])
    messages = model.start("instructions", "task")
    items, calls, usage, stop = model.query(messages)
    assert stop == "tool_use" and calls == [("c", "view_image", {"image_ids": ["i"]})]
    assert agent.normalized_usage("anthropic", usage)["input_tokens"] == 12
    messages.extend(items + model.results([("c", "image", ["i"])], image_tools))
    model.query(messages)
    path, headers, body = received[1]
    assert path == "/v1/messages" and headers["Authorization"] == "Bearer test-key" and headers["X-Test"] == "1"
    assert body["thinking"] == {"type": "adaptive"} and body["output_config"] == {"effort": "xhigh"}
    assert body["cache_control"] == {"type": "ephemeral"} and body["tool_choice"]["disable_parallel_tool_use"]
    assert body["messages"][1]["content"][0]["signature"] == "signed"
    image = body["messages"][2]["content"][0]["content"][-1]
    assert image["source"] == {"type": "base64", "media_type": "image/jpeg", "data": "anBn"}
