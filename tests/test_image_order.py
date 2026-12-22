"""The image judge receives every eligible image: images of experiments that the submission cites and the agent
viewed, after the explicitly cited ones; beyond the per-request cap they are read in batches."""
from alienlab import evaluate
from alienlab.agent import MAX_VIEW_IMAGES


def payload(experiments):
    evidence = [{"id": e, "images": [{"id": i} for i in images]} for e, images in experiments.items()]
    return {"hypotheses": [{"index": 0, "evidence_experiments": evidence}, {"index": 1, "evidence_experiments": evidence}]}


def test_experiment_id_brings_its_viewed_images_to_the_judge():
    hyps = [{"law": "cites img_0003 in prose", "evidence": ["exp_0002", "img_0003"]}, {"law": "x", "evidence": ["exp_0001"]}]
    pl = payload({"exp_0001": ["img_0001", "img_0002"], "exp_0002": ["img_0003", "img_0004"]})
    order = evaluate.image_order(pl, hyps, {"img_0001", "img_0002", "img_0003", "img_0004"})
    assert order == ["img_0003", "img_0001", "img_0002", "img_0004"]


def test_images_beyond_the_cap_are_read_in_batches(tmp_path, monkeypatch):
    images = [f"img_{k:04d}" for k in range(1, MAX_VIEW_IMAGES + 6)]
    pl = payload({"exp_0001": images})
    hyps = [{"law": "x", "evidence": ["exp_0001"]}, {"law": "y", "evidence": []}]
    sent = {}

    def fake(prompt, directory, config, lab, measurements, imgs=None, data=None, *, process=None):
        sent[directory.name] = list(imgs)
        measurements.update(tries=1, wall_seconds=0.0, tokens={})
        reply = ({"readings": {i: "reading" for i in imgs}} if directory.name.startswith("read-")
                 else {"laws": {}, "any_extra": False, "quote": ""})
        return process(reply)

    monkeypatch.setattr(evaluate, "judge", fake)
    usage = {}
    evaluate.image_verdict(pl, hyps, {i: {"source_experiment": "exp_0001"} for i in images}, set(images), tmp_path,
                           tmp_path / "judge", evaluate.JudgeConfig("http://judge.test/v1", "gpt-6.2-sol", None, "K", "sol"),
                           "lab", usage, process=lambda reply: reply)
    assert sent["judge"] == images[:MAX_VIEW_IMAGES] and sent["read-1"] == images[MAX_VIEW_IMAGES:]
    assert usage["images"] == len(images) and usage["requests"] == 2
