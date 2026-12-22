"""Judge transports: the archived request keeps the Chat Completions shape, and Responses and Messages replies
are read back as chat replies."""
import json

import pytest

from alienlab import evaluate


def config(profile="sol"):
    return evaluate.JudgeConfig("http://judge.test/v1", evaluate.JUDGES["profiles"][profile]["model"], None,
                                "TEST_JUDGE_KEY", profile)


REPLIES = {
    "chat": {"choices": [{"message": {"content": '{"ok": 1}'}}], "usage": {"prompt_tokens": 3}},
    "responses": {"output": [{"type": "reasoning"}, {"type": "message", "content": [
        {"type": "output_text", "text": '{"ok": 1}'}]}], "usage": {"input_tokens": 3, "output_tokens": 2},
        "status": "completed"},
    "messages": {"content": [{"type": "thinking", "thinking": "..."}, {"type": "text", "text": '```json\n{"ok": 1}\n```'}],
                 "usage": {"input_tokens": 3, "output_tokens": 2}, "stop_reason": "end_turn"},
}


@pytest.mark.parametrize("transport,profile", [("chat", "sol"), ("responses", "sol"), ("messages", "opus"),
                                               ("responses", "opus")])
def test_transports(tmp_path, monkeypatch, transport, profile):
    monkeypatch.setenv("TEST_JUDGE_KEY", "k-test")
    monkeypatch.setenv("ALIENLAB_JUDGE_TRANSPORT", transport)
    sent = {}

    def fake(url, body, headers, log):
        sent.update(url=url, body=body, headers=headers)
        return json.loads(json.dumps(REPLIES[transport]))

    monkeypatch.setattr(evaluate, "post", fake)
    usage = {}
    images = {"img_0001": {"experiment": "exp_0001"}}
    out = evaluate.judge("Return JSON.", tmp_path, config(profile), "lab", usage, images, lambda _: "QUJD",
                         process=lambda reply: reply)
    assert out == {"ok": 1}
    archived = json.loads((tmp_path / "request.json").read_text())
    assert archived["messages"][0]["content"][2]["image_url"]["url"] == "data:image/jpeg;base64,QUJD"
    suffix = {"chat": "/chat/completions", "responses": "/responses", "messages": "/messages"}[transport]
    assert sent["url"] == "http://judge.test/v1" + suffix
    if transport == "responses":
        assert sent["body"]["input"][0]["content"][2] == {"type": "input_image", "image_url": "data:image/jpeg;base64,QUJD"}
        if profile == "sol":
            assert sent["body"]["reasoning"] == {"effort": "high"} and sent["body"]["text"]["format"]["type"] == "json_object"
    if transport == "messages":
        assert sent["body"]["messages"][0]["content"][2]["source"] == {"type": "base64", "media_type": "image/jpeg",
                                                                        "data": "QUJD"}
        assert sent["headers"]["x-api-key"] == "k-test" and sent["body"]["output_config"] == {"effort": "high"}
    assert usage["tokens"]["prompt_tokens"] == 3


def test_default_transport_follows_profile(monkeypatch):
    monkeypatch.delenv("ALIENLAB_JUDGE_TRANSPORT", raising=False)
    assert evaluate.judge_transport(config("sol")) == "chat"
    assert evaluate.judge_transport(config("opus")) == "messages"
