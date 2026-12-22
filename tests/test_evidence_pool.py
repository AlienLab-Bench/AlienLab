"""Submission-level evidence: a record is judged with every experiment its submission cites, and a cited
experiment brings every image of it that the agent viewed."""
import json

import yaml

from alienlab import evaluate
from test_evaluation import BRIEF, HYPOTHESIS, RATIO, VALUE, Bench

EVENTS = [
    {"experiment": "exp_0001", "op": "bench.make", "args": ["a"]},
    {"source_experiment": "exp_0001", "op": "camera.photo", "return": {"image_id": "img_0001"}},
    {"source_experiment": "exp_0001", "op": "camera.photo", "return": {"image_id": "img_0002"}},
    {"experiment": "exp_0002", "op": "bench.make", "args": ["b"]},
    {"source_experiment": "exp_0002", "op": "camera.photo", "return": {"image_id": "img_0003"}},
]


def pairs(found):
    return {(e["id"], im["id"]) for e in found for im in e["images"]}


def test_cited_experiment_brings_its_viewed_images():
    found = evaluate.evidence({"evidence": ["exp_0001"]}, EVENTS, {"img_0001"}, {})
    assert pairs(found) == {("exp_0001", "img_0001")}  # img_0002 was never viewed
    assert evaluate.evidence({"evidence": ["img_0001"]}, EVENTS, {"img_0001"}, {}) == []  # image without its experiment
    observations = {}
    evaluate.evidence({"evidence": ["img_0003"]}, EVENTS, {"img_0003"}, {}, observations=observations)
    assert set(observations) == {"img_0003"}  # its lineage is still shown


def test_submission_citations_pool_records():
    records = [{"evidence": ["exp_0002", "img_0003"]}, {"evidence": ["exp_0001"]}, {}, {"evidence": ["exp_0002"]}]
    assert evaluate.submission_citations(records) == ["exp_0002", "img_0003", "exp_0001"]
    found = evaluate.evidence({"evidence": evaluate.submission_citations(records)}, EVENTS,
                              {"img_0001", "img_0003"}, {})
    assert pairs(found) == {("exp_0001", "img_0001"), ("exp_0002", "img_0003")}


def test_record_supported_by_a_sibling_citation(tmp_path, monkeypatch):
    lab = tmp_path / "lab"
    (lab / "references").mkdir(parents=True)
    (lab / "brief.yaml").write_text(yaml.safe_dump(BRIEF))
    suite = {"gain": {"dependence": [RATIO], "heldout": [VALUE | {"abs_tol": .1}]}}
    (lab / "heldout.py").write_text(f"def tests(world, example):\n    return {suite!r}")
    example = {"id": "phys-test/1", "seed": 1, "shifts": {"gain": {"factor": 2}}}
    (lab / "references/phys-test.json").write_text(json.dumps(
        {example["id"]: {"gain": {"change": "doubled", "closest_alternative": "drift"}}}))
    monkeypatch.setattr(evaluate, "load_environment", lambda _: (Bench, [example]))
    # Record 0 states the change and cites only the experiment; record 1 cites the image.
    hypotheses = [HYPOTHESIS | {"evidence": ["exp_0001"]},
                  HYPOTHESIS | {"output": {"quantity": "z", "unit": "m"}, "law": "reading helper",
                                "evidence": ["img_0001"]}]
    attempt = tmp_path / "attempts/model/attempt"
    (attempt / "log").mkdir(parents=True)
    (attempt / "result.json").write_text(json.dumps(dict(directory=str(lab), env="phys-test", model="model",
        example=example["id"], hypotheses=hypotheses, outcome="committed")))
    (attempt / "log/views.jsonl").write_text(json.dumps({"image_id": "img_0001"}))
    (attempt / "log/trajectory.jsonl").write_text("\n".join(map(json.dumps, [
        {"experiment": "exp_0001", "op": "bench.make"},
        {"source_experiment": "exp_0001", "return": {"image_id": "img_0001"}}])))
    seen = {}

    def verdict(payload, *args, process):
        seen.update({h["index"]: h["evidence_experiments"] for h in payload["hypotheses"]})
        return process({"laws": {"gain": [{"hypothesis": 0, "varies_or_measures": True, "separates": True,
                                           "observations": [{"experiment": "exp_0001", "image": "img_0001",
                                                             "feature": "pointer at 4"}]}]},
                        "any_extra": False, "quote": ""})

    monkeypatch.setattr(evaluate, "judge", lambda *args: {"changes": []})
    monkeypatch.setattr(evaluate, "image_verdict", verdict)
    score = json.loads(evaluate.score_episode(attempt, tmp_path / "scores").read_text())
    assert all(pairs(found) == {("exp_0001", "img_0001")} for found in seen.values()) and len(seen) == 2
    law = score["laws"]["gain"]
    assert law["endorsements"][0]["supported"] and law["grounded"] and score["complete"]
