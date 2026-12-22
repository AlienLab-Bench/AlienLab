import json
from pathlib import Path

import numpy as np
import pytest
import yaml

from alienlab.core import Clip, Env, Img, LocalLab, World, op
from alienlab import evaluate, hypotheses
from alienlab.hypotheses import Relations, validate_suite


BRIEF = {"title": "Test bench", "objective": "Measure y.", "budget": {"experiments": 2, "images": 12, "rounds": 50},
         "variables": [{"name": "x", "unit": "m", "kind": "control"}, {"name": "y", "unit": "m", "kind": "observable"}]}
HYPOTHESIS = {"law": "doubled gain", "inputs": {"x": "m"}, "output": {"quantity": "y", "unit": "m"},
              "expression": "2*x"}
VALUE = {"id": "value", "quantity": "y", "points": [{"x": 2}], "reference": 4}
RATIO = {"id": "ratio", "quantity": "y", "points": [{"x": 2}, {"x": 1}], "reference": 2, "combine": "ratio"}


class Bench(Env):
    id = "bench"

    def reset(self):
        self.samples = {}
        self.default = None

    @op("bench.make", kind="experiment")
    def make(self, name, default=False):
        if not name:
            raise ValueError("Name required.")
        self.samples[name] = self.experiment_id
        if default:
            self.default = name
        return name

    @op("camera.photo", kind="observe")
    def photo(self, view="room", target=None):
        source = self.samples[target or self.default] if view == "sample" else None
        return Img(self.render, None, view, source_experiment=source)

    @op("camera.record", kind="observe")
    def record(self, target):
        return Clip(self.render, [None, None], [0, 1], source_experiment=self.samples[target])

    def render(self, snap, view, box=None, size=(1024, 768)):
        return np.zeros((size[1], size[0], 3), dtype=np.uint8)


def test_producers_and_evidence(tmp_path):
    lab = LocalLab(Bench(World()), {}, tmp_path, brief=BRIEF)
    assert lab.bench.make("a", True) == "a"
    assert lab.bench.make("") == "Error: Name required."
    assert lab.bench.make("b") == "b"
    explicit = lab.camera.photo("sample", "a")
    default = lab.camera.photo("sample")
    room = lab.camera.photo()
    clip = lab.camera.record("a")
    frame, sheet, strobe = clip.frame(0), clip.sheet(), clip.strobe()
    zoom = default.zoom(0, 0, 512, 384)
    assert list(map(str, (explicit, default, room, frame, sheet, strobe, zoom))) == [
        "Img img_0001: sample 1024x768, from exp_0001", "Img img_0002: sample 1024x768, from exp_0001",
        "Img img_0003: room 1024x768", "Img img_0005: side 1024x768, from exp_0001",
        "Img img_0006: sheet 1024x384, from exp_0001", "Img img_0007: strobe 1024x768, from exp_0001",
        "Img img_0008: sample 1024x768, from exp_0001"]
    assert [e["source_experiment"] for e in lab.events if "source_experiment" in e] == [
        "exp_0001", "exp_0001", None, "exp_0001", "exp_0001", "exp_0001", "exp_0001", "exp_0001"]
    images = [f"img_{obj._id:04d}" for obj in [explicit, default, room, frame, sheet, strobe, zoom]]
    ids = ["exp_0001", "exp_0002", *images]
    found = evaluate.evidence({"evidence": ids}, lab.events, set(images[1:]), {})
    assert [(e["id"], [im["id"] for im in e["images"]]) for e in found] == [("exp_0001", [images[1], *images[3:]])]

    observations = [im["observation"] for im in found[0]["images"]]
    assert observations[0][0]["inputs"] == {"view": "sample", "target": None}
    assert observations[1][0]["inputs"]["target"] == "a"
    assert found[0]["calls_after_producer"][-1]["op"] == "camera.record"
    assert observations[0][0]["history_at_acquisition"] == 2  # A selected again after preparing B
    assert observations[-1][0]["history_at_acquisition"] == 2  # zoom keeps the original exposure
    assert observations[1][-1]["times"] == [0.]
    assert observations[2][-1]["times"] == [0., 1.]
    assert observations[3][-1]["times"] == [0., 1.]
    assert observations[-1][-1]["box"] == (0., 0., 512., 384.)
    assert [e["inputs"]["name"] for e in found[0]["history_through_producer"]] == ["a"]


def test_sheet_zoom_joins_only_visible_producers(tmp_path):
    class MixedBench(Bench):
        @op("camera.record", kind="observe")
        def record(self, target):
            return Clip(self.render, [None, None, None], [0, 1, 2],
                        frame_sources=[self.samples[target], self.samples["b"], None])

    lab = LocalLab(MixedBench(World()), {}, tmp_path, brief=BRIEF)
    lab.bench.make("a")
    lab.bench.make("b")
    sheet = lab.camera.record("a").sheet()
    zoom = sheet.zoom(20, 20, 250, 100)
    room = sheet.zoom(720, 20, 950, 70)
    assert str(sheet) == "Img img_0002: sheet 1020x255, from exp_0001, exp_0002"
    assert str(zoom) == "Img img_0003: sheet 1020x255, from exp_0001"
    assert str(room) == "Img img_0004: sheet 1020x255"
    ids = [f"img_{image._id:04d}" for image in (zoom, room)]
    found = evaluate.evidence({"evidence": ["exp_0001", "exp_0002", *ids]}, lab.events, set(ids), {})
    assert lab.events[-1]["source_experiment"] is None
    assert [group["id"] for group in found] == ["exp_0001"]
    assert found[0]["images"][0]["observation"][-1]["times"] == [0.]


def test_zoom_evidence_requires_a_visible_measurement_when_provided(tmp_path, monkeypatch):
    from alienlab.agent import Tools

    bench = Bench(World())
    monkeypatch.setattr(bench, "evidence_points", lambda snap, view: [(512, 384)], raising=False)
    lab = LocalLab(bench, {}, tmp_path, brief=BRIEF)
    lab.bench.make("a", True)
    photo = lab.camera.photo("sample")
    empty_crop = photo.zoom(0, 0, 100, 75)
    visible_crop = photo.zoom(460, 345, 560, 420)
    assert [e["source_experiment"] for e in lab.events[-2:]] == [None, "exp_0001"]
    assert str(empty_crop) == "Img img_0002: sample 1024x768, from exp_0001"
    assert str(visible_crop) == "Img img_0003: sample 1024x768, from exp_0001"
    labels = [label for label, _ in Tools(None, tmp_path).labeled_images(["img_0002", "img_0003"])]
    assert labels == ["img_0002, from exp_0001", "img_0003, from exp_0001"]


def test_auxiliary_of_combined_claim_can_supply_test_quantity():
    combined = HYPOTHESIS | {"output": {"quantity": "z", "unit": "m"},
                             "expression": "3*x", "auxiliary": ["y = 2*x"]}
    relations = Relations([HYPOTHESIS | {"expression": "x"}, combined], BRIEF)
    assert relations.run_test(VALUE, 1) == (True, 4., {("auxiliary", (1, 0))})
    assert not relations.run_test(VALUE, 0)[0]


def test_conditional_resolves_only_selected_inputs():
    branch = HYPOTHESIS | {"expression": "2*x if mode == 'standard' else z"}
    other = HYPOTHESIS | {"output": {"quantity": "z", "unit": "m"}, "expression": "3*x"}
    relations = Relations([branch, other], BRIEF)
    assert relations.predict("y", {"mode": "standard", "x": 2}) == (4., {("hypothesis", 0)})
    assert relations.predict("y", {"mode": "special", "x": 2}) == (6., {("hypothesis", 0), ("hypothesis", 1)})
    assert relations.predict("y", {"mode": "special"}) == (None, set())


def test_shared_auxiliary_stages_are_evaluated_once(monkeypatch):
    stages = ["stage_0 = x"] + [f"stage_{i} = stage_{i-1} + stage_{i-1}" for i in range(1, 17)]
    relations = Relations([HYPOTHESIS | {"expression": "stage_16", "auxiliary": stages}], BRIEF)
    evaluated = []
    original = hypotheses.evaluate

    def count(tree, values, resolve):
        evaluated.append(tree)
        return original(tree, values, resolve)

    monkeypatch.setattr(hypotheses, "evaluate", count)
    prediction, used = relations.predict("y", {"x": 2})
    assert prediction == 2**17
    assert used == {("hypothesis", 0)} | {("auxiliary", (0, i)) for i in range(len(stages))}
    assert len(evaluated) == 1 + len(stages)


def test_cycle_fallback_depends_on_the_resolution_path():
    relation = HYPOTHESIS | {"expression": "a + b", "auxiliary": ["a = b + 1", "a = 10", "b = a + 1", "b = 20"]}
    expected = {("hypothesis", 0)} | {("auxiliary", (0, i)) for i in range(4)}
    assert Relations([relation], BRIEF).predict("y", {}) == (34., expected)


def test_prediction_budget_exhaustion_fails_the_test(monkeypatch):
    relation = HYPOTHESIS | {"expression": "2*z", "auxiliary": ["z = 1/x"] * 5 + ["z = 2"]}
    monkeypatch.setattr(hypotheses, "MAX_RELATION_ATTEMPTS", 4)
    relations = Relations([relation], BRIEF)
    points = []
    assert relations.run_test(VALUE | {"points": [{"x": 0}]}, points=points) == (False, None, set())
    assert points == [{"inputs": {"x": 0}, "prediction": None, "primary": [], "auxiliary": []}]
    assert relations.run_test(VALUE | {"points": [{"x": .5}]})[0]


def test_expression_bounds_large_integer_operations():
    assert hypotheses.evaluate(hypotheses.parse("(2**10000)**10000"), {}) is None
    assert hypotheses.evaluate(hypotheses.parse("2**10000"), {}) is None
    assert hypotheses.evaluate(hypotheses.parse("round(42, -(2**10000))"), {}) == 0.


def test_combined_output_uses_other_submitted_laws_for_its_inputs():
    measured = HYPOTHESIS | {"output": {"quantity": "z", "unit": "m"}, "expression": "2*x"}
    combined = HYPOTHESIS | {"expression": "z", "auxiliary": ["z = x"]}
    assert Relations([measured, combined], BRIEF).run_test(VALUE, 1)[0]


def test_failed_render_and_visible_name(tmp_path, monkeypatch):
    bench = Bench(World())
    lab = LocalLab(bench, {}, tmp_path, brief=BRIEF, words={"camera": ["gas", "AgNO3"]})
    assert "lab.camera.photo" in lab.inspect("gas")
    assert "lab.camera.photo" in lab.inspect("AgNO3")
    assert "lab.camera.photo" in lab.inspect("cameras")
    def fail(*args):
        raise RuntimeError("renderer failed")
    monkeypatch.setattr(bench, "render", fail)
    assert lab.camera.photo() == "Error: internal lab error; the request was not completed."
    assert lab.remaining()["images"] == 12
    assert not lab._objects and not list((tmp_path / "images").iterdir())


def test_parameter_requires_unit():
    from alienlab.hypotheses import check
    bad = HYPOTHESIS | {"expression": "k*x", "parameters": {"k": {"value": 2}}}
    assert check([bad], BRIEF)
    bad["parameters"]["k"]["unit"] = "1"
    assert not check([bad], BRIEF)


def test_secondary_matched_hypothesis_required_at_every_point():
    relations = Relations([HYPOTHESIS], BRIEF)
    assert relations.run_test(RATIO, 0)[0]
    override = RATIO | {"points": [{"x": 2, "y": 4}, {"x": 1}]}
    assert relations.run_test(override)[0]
    assert not relations.run_test(override, 0)[0]


def test_a_second_matching_hypothesis_can_supply_the_prediction():
    relations = Relations([HYPOTHESIS | {"expression": "4*x"}, HYPOTHESIS], BRIEF)
    assert not relations.run_test(VALUE, 0)[0]
    assert relations.run_test(VALUE, (0, 1)) == (True, 4., {("hypothesis", 1)})


def test_suite_requires_both_groups_and_absolute_heldout():
    assert validate_suite({"gain": {"dependence": [RATIO], "heldout": [VALUE]}}, {"gain"}, BRIEF)
    with pytest.raises(ValueError, match="nonempty"):
        validate_suite({"gain": {"dependence": [], "heldout": [VALUE]}}, {"gain"}, BRIEF)
    with pytest.raises(ValueError, match="absent from the brief"):
        validate_suite({"gain": {"dependence": [RATIO], "heldout": [VALUE | {"quantity": "unknown"}]}},
                       {"gain"}, BRIEF)
    with pytest.raises(ValueError, match="invalid heldout"):
        validate_suite({"gain": {"dependence": [VALUE], "heldout": [RATIO]}}, {"gain"}, BRIEF)


def dense_gain():
    return [VALUE | dict(id=f"gain_{x}", points=[{"x": x}], reference=2*x,
                         region="inside" if x < 32 else "outside") for x in range(2, 62)]


def test_dense_region_quotas_and_finite_enumeration():
    points = dense_gain()
    suite = {"gain": {"dependence": [RATIO], "heldout": points}}
    assert validate_suite(suite, {"gain"}, BRIEF, finite_domains={})
    points[-1]["region"] = "inside"
    with pytest.raises(ValueError, match="region counts"):
        validate_suite(suite, {"gain"}, BRIEF, finite_domains={})
    points[-1].update(region="outside", points=points[0]["points"])
    with pytest.raises(ValueError, match="duplicate held-out condition"):
        validate_suite(suite, {"gain"}, BRIEF, finite_domains={})
    suite["gain"]["heldout"] = points[:2]
    domain = {"inside": 2, "outside": 0, "reason": "The selector has exactly two positions."}
    assert validate_suite(suite, {"gain"}, BRIEF, finite_domains={"gain": domain})
    with pytest.raises(ValueError, match="region counts"):
        validate_suite(suite, {"gain"}, BRIEF, finite_domains={"gain": domain | {"inside": 3}})
    with pytest.raises(ValueError, match="reason"):
        validate_suite(suite, {"gain"}, BRIEF, finite_domains={"gain": domain | {"reason": ""}})


def test_fast_plant_segregation_at_sixteen_sites():
    from alienlab.core.loading import module_at, world_for

    lab = evaluate.ROOT / "labs/biology/bio-fast-plant-selection"
    example = yaml.safe_load((lab / "examples.yaml").read_text())["examples"][1]
    world = world_for(example)
    heldout = module_at(lab / "heldout.py")
    cases = [test for test in heldout.tests(world, example)[heldout.A]["heldout"]
             for point in test["points"] if point["N_sites"] == 16 and not point["tester"]]
    reference = {"output": {"quantity": "f_plain"}, "expression": "(1 - p_A) * (1 if tester else 0.5)",
                 "parameters": {"p_A": {"value": world.call(heldout.A, selection_quantile=0)}}}
    relations = Relations([reference], yaml.safe_load((lab / "brief.yaml").read_text()))
    assert cases
    for case in cases:
        assert case["reference"] == 3 / 16
        passed, prediction, _ = relations.run_test(case)
        assert passed and prediction == pytest.approx(0.15)


@pytest.mark.parametrize("factual,hypotheses,expected,malformed_tries", [
    (False, [HYPOTHESIS | {"evidence": ["exp_0001", "img_0001"]}], (1, 0.5, 0, False, None, 0), 0),
    (False, [HYPOTHESIS, HYPOTHESIS | {"expression": "4*x", "evidence": ["exp_0001", "img_0001"]}],
     (1, 1, 0, False, None, 0), 0),
    (False, [HYPOTHESIS | {"expression": "2*x*x", "evidence": ["exp_0001", "img_0001"]},
             HYPOTHESIS | {"evidence": ["exp_0001", "img_0001"]}], (2/3, 0, 2/3, False, None, 1), 0),
    pytest.param(False, [HYPOTHESIS | {"expression": "2*x*x", "evidence": ["exp_0001", "img_0001"]},
                         HYPOTHESIS | {"evidence": ["exp_0001", "img_0001"]}], (2/3, 0, 2/3, False, None, 1), 1,
                 id="retry-misspelled-key"),
    (False, [HYPOTHESIS], (0, 0.5, 0, False, None, 1), 0),
    pytest.param(False, [HYPOTHESIS | {"evidence": ["exp_0001", "img_0001"]}], None, 3, id="retry-exhausted"),
    (False, None, (0, 0, 0, False, None, 0), 0),
    (True, [], (None, None, None, False, True, 0), 0),
    (True, None, (None, None, None, False, False, 0), 0),
    (True, [HYPOTHESIS], (None, None, None, False, False, 1), 0),
])
def test_attempt_metrics(tmp_path, monkeypatch, factual, hypotheses, expected, malformed_tries):
    lab = tmp_path / "lab"
    (lab / "references").mkdir(parents=True)
    (lab / "brief.yaml").write_text(yaml.safe_dump(BRIEF))
    heldout = dense_gain()
    if len(hypotheses or []) != 2:
        for test in heldout[30:]:
            test["reference"] += 1
    (lab / "heldout.py").write_text(
        f"FINITE_DOMAINS = {{}}\ndef tests(world, example):\n    return {dict(gain=dict(dependence=[RATIO], heldout=heldout))!r}\n")
    (lab / "references/phys-test.json").write_text(json.dumps(
        {"phys-test/1": {"gain": {"change": "gain doubled", "closest_alternative": "bad scale", "context_rivals": ["unused rival"]}}}))
    example = {"id": "phys-test/1", "seed": 1, "shifts": {"gain": {"factor": 2}}}
    monkeypatch.setattr(evaluate, "load_environment", lambda _: (Bench, [example]))
    config = evaluate.JudgeConfig("http://unused", "judge", None, "TEST_JUDGE_KEY")
    monkeypatch.setenv("TEST_JUDGE_KEY", "test-secret")
    monkeypatch.setattr(evaluate.Tools, "image_data", lambda *_: "fixture-image")
    image_requests = []

    def post(url, body, headers, log):
        content = body["messages"][0]["content"]
        prompt = content[0]["text"] if isinstance(content, list) else content
        records = [i for i, h in enumerate(hypotheses) if h.get("evidence") or i == len(hypotheses)-1]
        assert "unused rival" not in prompt
        if prompt.startswith(evaluate.LEGACY_PROMPT):
            reply = {"changes": [{"hypothesis": i, "law": "gain", "varies_or_measures": True,
                                  "separates": True} for i in records]}
        else:
            image_requests.append(json.dumps(body))
            rows = [{"hypothesis": i, "varies_or_measures": True, "separates": True, "reason": "two settings",
                     "observations": [{"experiment": "exp_0001", "image": "img_0001", "feature": "pointer at 4"}]}
                    for i in records]
            if len(image_requests) <= malformed_tries:
                rows[-1]["vararies_or_measures"] = rows[-1].pop("varies_or_measures")
            reply = {"laws": {} if factual else {"gain": rows},
                     "any_extra": factual, "quote": "doubled gain" if factual else ""}
        return {"choices": [{"message": {"content": json.dumps(reply)}}], "usage": {"total_tokens": 7}}

    monkeypatch.setattr(evaluate, "post", post)
    attempt = tmp_path / "attempts/model/attempt"
    (attempt / "log").mkdir(parents=True)
    (attempt / "result.json").write_text(json.dumps(dict(directory=str(lab), env="phys-test", model="model",
        example=example["id"], factual=factual, hypotheses=hypotheses,
        outcome="committed" if hypotheses is not None else "budget_exhausted")))
    trace = [{"experiment": "exp_0001", "op": "bench.make", "args": ["a"], "kwargs": {}},
             {"source_experiment": "exp_0001", "return": {"image_id": "img_0001"}}]
    (attempt / "log/trajectory.jsonl").write_text("\n".join(map(json.dumps, trace)))
    (attempt / "log/views.jsonl").write_text(json.dumps({"image_id": "img_0001"}))
    out = tmp_path / "scores"
    judge_dir = out / "attempts/model/attempt/judge"
    if expected is None:
        with pytest.raises(ValueError, match="boolean varies_or_measures"):
            evaluate.score_episode(attempt, out, config)
        assert len(image_requests) == 3
        assert not (judge_dir.parent / "score.json").exists()
        for name in ("response.try1.json", "response.try2.json", "response.json"):
            assert "vararies_or_measures" in (judge_dir / name).read_text()
        return
    score = json.loads(evaluate.score_episode(attempt, out, config).read_text())
    if malformed_tries:
        assert image_requests == [image_requests[0]] * 2
        assert "vararies_or_measures" in (judge_dir / "response.try1.json").read_text()
        final = json.loads((judge_dir / "response.json").read_text())
        assert final["laws"]["gain"][-1]["varies_or_measures"] is True
        assert [row["hypothesis"] for row in score["laws"]["gain"]["endorsements"]] == [0, 1]
        assert score["judge_usage"]["tries"] == 2
        assert score["judge_usage"]["tokens"]["total_tokens"] == 14
    assert tuple(score[k] for k in ("law_f1", "pred_acc", "joint_f1", "solved", "no_change", "false_claims")) == expected
    assert score["valid_commit"] == (hypotheses is not None)
    assert score["any_extra"] == bool(factual and hypotheses)
    assert score["level"] == "1-Law"
    if factual:
        assert score["coverage"] is score["grounded"] is score["complete"] is None
    else:
        assert score["coverage"] == (expected[1] == 1)
        assert score["grounded"] == score["complete"] == False
        if hypotheses:
            contrast = score["laws"]["gain"]["dependence"][0]
            assert [p["primary"] for p in contrast["points"]] == [[0], [0]]
    assert score["judge_model"] == config.model


def test_judge_file_config_and_stable_lab_key(tmp_path, monkeypatch):
    import argparse

    secret = "fixture-secret"
    key_file = tmp_path / "credential"
    key_file.write_text(secret + "\n")
    monkeypatch.setenv("ALIENLAB_JUDGE_BASE_URL", "https://judge.test/v1/")
    monkeypatch.setenv("ALIENLAB_JUDGE_MODEL", "environment-model")
    monkeypatch.setenv("ALIENLAB_JUDGE_API_KEY_ENV", "UNUSED_KEY")
    parser = argparse.ArgumentParser()
    evaluate.add_judge_options(parser)
    config = evaluate.JudgeConfig.from_args(
        parser.parse_args(["--judge-model", "cli-model", "--judge-api-key-file", str(key_file)]))
    requests = []

    def post(url, body, headers, log):
        requests.append((url, body))
        assert headers["Authorization"] == f"Bearer {secret}"
        return {"choices": [{"message": {"content": '{"changes": []}'}}],
                "usage": {"prompt_tokens": 100, "completion_tokens": 20}}

    monkeypatch.setattr(evaluate, "post", post)
    measurements = {}
    for i in (1, 2):
        assert evaluate.judge(f"case {i}", tmp_path / str(i), config, "test-lab", measurements) == {"changes": []}
    assert {url for url, _ in requests} == {"https://judge.test/v1/chat/completions"}
    assert {body["model"] for _, body in requests} == {"cli-model"}
    assert {body["prompt_cache_key"] for _, body in requests} == {"alienlab:test-lab"}
    assert measurements["tokens"] == {"prompt_tokens": 100, "completion_tokens": 20}
    assert all(secret not in file.read_text() for file in tmp_path.glob("*/*"))


def test_image_batches_and_record_local_witness(tmp_path, monkeypatch):
    import argparse
    from PIL import Image
    from alienlab.agent import Tools

    monkeypatch.setattr(evaluate, "MAX_VIEW_IMAGES", 2)
    config = evaluate.JudgeConfig.from_args(argparse.Namespace(judge_profile="sol", judge_api_key_env="TEST_JUDGE_KEY"))
    monkeypatch.setenv("TEST_JUDGE_KEY", "test-secret")
    (tmp_path / "images").mkdir()
    ids = [f"img_{i:04}" for i in range(4)]
    for i, image_id in enumerate(ids):
        Image.new("RGB", (9+i, 7), "blue").save(tmp_path / "images" / f"{image_id}.png")
    hs = [{"law": "contrast in img_0002", "evidence": ids[:3]}, {"law": "another law", "evidence": [ids[3]]}]
    expected = {"laws": {}, "any_extra": False, "quote": ""}
    replies = iter(["{", '{"readings": {}}', json.dumps({"readings": {i: "pointer at 4" for i in ids[:2]}}),
                    json.dumps(expected)])
    requests = []

    def post(url, body, headers, log):
        assert url == "https://api.openai.com/v1/chat/completions"
        assert body["model"] == "gpt-6.2-sol" and body["reasoning_effort"] == "high"
        assert body["response_format"] == {"type": "json_object"}
        requests.append(json.dumps(body))
        return {"choices": [{"message": {"content": next(replies)}}], "usage": {"total_tokens": 7}}

    monkeypatch.setattr(evaluate, "post", post)
    usage = {}
    dest = tmp_path / "judge"
    verdict = evaluate.image_verdict({}, hs, {}, set(ids), tmp_path, dest, config, "bench", usage,
                                     process=lambda reply: reply)
    assert verdict == expected and usage["tokens"]["total_tokens"] == 28
    assert requests[:3] == [requests[0]] * 3
    assert usage["tries_by_request"] == {"read-1": 3, "judge": 1}
    assert evaluate.J2_EXTRA_RULE in json.loads(requests[-1])["messages"][0]["content"][0]["text"]
    assert (dest / "read-1/response.try1.json").read_text() == "{"
    assert json.loads((dest / "read-1/response.try2.json").read_text()) == {"readings": {}}
    assert json.loads((dest / "read-1/response.json").read_text()) == {"readings": {i: "pointer at 4" for i in ids[:2]}}
    assert not (tmp_path / "agent.jsonl").exists()
    for folder, batch in [(dest, ids[2:]), (dest / "read-1", ids[:2])]:
        assert json.loads((folder / "images.json").read_text()) == batch
        parts = json.loads((folder / "request.json").read_text())["messages"][0]["content"]
        for i, image_id in enumerate(batch):
            assert parts[2+2*i]["image_url"]["url"] == "data:image/jpeg;base64," + Tools(None, tmp_path).image_data(image_id)
    record = {"hypothesis": 0, "varies_or_measures": True, "separates": True,
              "observations": [{"experiment": "exp_1", "image": ids[3], "feature": "graduation"}]}
    laws = {"a": {"endorsements": []}}
    evaluate.endorsements({**expected, "laws": {"a": [record]}},
                          [[], [{"id": "exp_1", "images": [{"id": ids[3]}]}]], hs, laws)
    assert not laws["a"]["endorsements"][0]["supported"]


def test_consecutive_tally_pages_need_every_view_on_the_same_producer():
    ids = ["img_0001", "img_0002", "img_0003"]
    span = {"experiment": "exp_0001", "image": "img_0001–img_0003", "feature": "three tally pages: 4, 5, 6"}
    row = {"hypothesis": 0, "varies_or_measures": True, "separates": True, "observations": [span]}
    for images, supported in [(ids, True), (ids[::2], False)]:
        laws = {"a": {"endorsements": []}}
        evaluate.endorsements({"laws": {"a": [row]}, "any_extra": False, "quote": ""},
                              [[{"id": "exp_0001", "images": [{"id": i} for i in images]}]], [{}], laws)
        assert laws["a"]["endorsements"][0]["supported"] is supported


def test_responses_keeps_request_prefix(tmp_path, monkeypatch):
    from alienlab import agent

    images = tmp_path / "images"
    images.mkdir()
    agent.Image.new("RGB", (8, 8)).save(images / "img_0001.png")
    (tmp_path / "trajectory.jsonl").write_text(json.dumps({"return": {"image_id": "img_0001"},
                                                          "source_experiment": None}) + "\n")
    tools = agent.Tools(tmp_path, tmp_path)
    requests = []
    reasoning = {"type": "reasoning", "id": "rs_1", "encrypted_content": "opaque"}
    usage = {"input_tokens": 2048, "input_tokens_details": {"cached_tokens": 1024},
             "output_tokens": 100, "output_tokens_details": {"reasoning_tokens": 80}}

    def post(url, body, headers, log):
        requests.append((json.loads(json.dumps(body)), dict(headers)))
        return {"output": [reasoning], "usage": usage, "status": "completed"}

    monkeypatch.setattr(agent, "post", post)
    model = agent.OpenAIResponses("https://judge.test/v1", "model", "key", "xhigh", tmp_path)
    history = model.start("system", "task")
    history.extend(model.results([("call_1", "view", ["img_0001"])], tools))
    items, _, reported_usage, _ = model.query(history)
    assert items[0] is reasoning
    assert reported_usage == usage
    history.extend(items)

    def unexpected_encode(*args):
        pytest.fail("The same image was encoded twice")

    monkeypatch.setattr(agent.Image, "open", unexpected_encode)
    history.extend(model.results([("call_2", "view again", ["img_0001"])], tools))
    model.query(history)
    (before, first_headers), (after, second_headers) = requests
    assert json.dumps(before["input"]) == json.dumps(after["input"][:len(before["input"])])
    assert after["input"][2]["content"][1] == after["input"][5]["content"][1]
    assert "<jpeg>" in json.dumps(agent.stripped(history))


def test_view_image_batch_limit_is_independent_of_png_size(tmp_path):
    from alienlab.agent import MAX_VIEW_IMAGES, Tools

    images = tmp_path / "images"
    images.mkdir()
    ids = [f"img_{i:04d}" for i in range(MAX_VIEW_IMAGES + 1)]
    for image_id in ids:
        (images / f"{image_id}.png").touch()
    with (images / f"{ids[0]}.png").open("wb") as file:
        file.truncate(12_000_001)
    tools = Tools(tmp_path, tmp_path)
    assert tools.view_image(ids[:-1])[1] == ids[:-1]
    assert not tools.view_image(ids)[1]


def test_copper_default_resolves_older_digest(tmp_path, monkeypatch):
    from alienlab.core.loading import load_environment, world_for

    source = evaluate.ROOT / "labs/chemistry/chem-copper-composition"
    cls, examples = load_environment(source)
    monkeypatch.setattr(cls, "render", Bench.render)
    lab = LocalLab(cls(world_for(examples[0])), examples[0], tmp_path, brief=yaml.safe_load(
        (source / "brief.yaml").read_text()))
    assert not lab.fraction.digest("A", source="standard", copper_mmol=.01).startswith("Error")
    assert not lab.ammonia.titrate("B", source="standard").startswith("Error")
    lab.camera.photo(view="copper")
    assert lab.events[-1]["source_experiment"] == "exp_0001"
    lab.camera.photo(view="burette")
    assert lab.events[-1]["source_experiment"] == "exp_0002"


def test_iron_photo_selects_developed_or_unprocessed_sample(tmp_path, monkeypatch):
    from alienlab.core.loading import load_environment, world_for

    source = evaluate.ROOT / "labs/chemistry/chem-iron-colorimetry"
    cls, examples = load_environment(source)
    monkeypatch.setattr(cls, "render", Bench.render)
    lab = LocalLab(cls(world_for(examples[0])), examples[0], tmp_path, brief=yaml.safe_load(
        (source / "brief.yaml").read_text()))
    lab.iron.develop("standard", "A")
    lab.sample.digest("B", sample="reference")
    lab.camera.photo(view="green", target="A")
    assert lab.events[-1]["source_experiment"] == "exp_0001"
    lab.camera.photo(view="green")
    assert lab.events[-1]["source_experiment"] is None
    lab.camera.photo()
    assert lab.events[-1]["source_experiment"] is None


def test_rounds_charge_tool_calls(tmp_path):
    from alienlab.agent import run_loop

    responses = iter([
        ([], [], {}, "stop"),
        ([], [("1", "execute", {"code": "print(1)"})], {}, "tool_calls"),
        ([], [("2", "view_image", {"image_ids": ["img_0001"]})], {}, "tool_calls"),
    ])

    class Model:
        def query(self, messages):
            return next(responses)

        def results(self, results, tools):
            return [{"content": result[1]} for result in results]

    class Tools:
        def remaining(self, rounds):
            return f" [{rounds} left]"

        def execute(self, code):
            return "Executed.", []

        def view_image(self, image_ids):
            return "Viewed.", image_ids

    messages = []
    outcome, rounds, reason = run_loop(Model(), Tools(), messages, 2, 100, tmp_path / "agent.jsonl", lambda: False)
    assert (outcome, rounds, reason) == ("budget_exhausted", 2, "rounds")
    assert [m["content"].rsplit(" ", 2)[-2] for m in messages] == ["[2", "[1", "[0"]


def test_server_settles_disconnected_requests(tmp_path, monkeypatch):
    from multiprocessing import get_context
    from multiprocessing.connection import Client
    import time

    from alienlab import serve
    from alienlab.alienlab_client import Lab

    directory = tmp_path / "bench"
    work = tmp_path / "work"
    directory.mkdir()
    work.mkdir()
    (directory / "brief.yaml").write_text(yaml.safe_dump(BRIEF))
    example = {"id": "bench/1", "seed": 1, "shifts": {}}
    monkeypatch.setattr(serve, "load_environment", lambda _: (Bench, [example]))
    monkeypatch.chdir(work)
    server = get_context("fork").Process(target=serve.serve, args=(directory, "1", work, tmp_path / "log"))
    server.start()
    try:
        for _ in range(200):
            if (work / "lab.sock").exists():
                break
            time.sleep(.01)
        # Disconnect after the server produced the reply but before the receipt.
        for op, args in [("camera.photo", []), ("bench.make", ["kept"])]:
            with Client("lab.sock", family="AF_UNIX") as conn:
                assert conn.recv() == ("Program connected.", None)
                conn.send_bytes(json.dumps(["op", None, op, args, {}]).encode())
                conn.recv()
        client = Lab(".")
        # Use a relative socket in the test to fit AF_UNIX's pathname length limit.
        from pathlib import Path
        client.workdir = Path(".")
        assert "lab.camera.photo" in client.inspect("camera")
        assert client.recovered == "kept"
        assert json.loads((tmp_path / "log/remaining.json").read_text()) == {"experiments": 1, "images": 12}
        assert not list((tmp_path / "log/images").glob("*.png"))
        assert str(client.camera.photo()) == "Img img_0002: room 1024x768"
        assert client.bench.make("newer") == "newer"
        photo = client.camera.photo("sample", "kept")
        assert str(photo) == "Img img_0003: sample 1024x768, from exp_0001"
        assert str(photo.zoom(0, 0, 512, 384)) == "Img img_0004: sample 1024x768, from exp_0001"
        assert client.commit_laws([]).startswith("Hypotheses committed")
        client._connection.close()
    finally:
        server.join(2)
        if server.is_alive():
            server.terminate()
            server.join()


def test_render_failure_is_refunded_and_server_still_accepts_commit(tmp_path, monkeypatch):
    from multiprocessing import get_context
    from pathlib import Path
    import time

    from alienlab import serve
    from alienlab.alienlab_client import Lab

    class BrokenRender(Bench):
        def render(self, snap, view, box=None, size=(1024, 768)):
            if view != "room" or box[2] - box[0] < 1024:
                if self.world.shifts:
                    raise RuntimeError("alien renderer details")
                raise ValueError("factual renderer details")
            return super().render(snap, view, box, size)

    directory = tmp_path / "bench"
    directory.mkdir()
    (directory / "brief.yaml").write_text(yaml.safe_dump(BRIEF))
    example = {"id": "bench/1", "seed": 1, "shifts": {"toy": {"gain": 2}}}
    monkeypatch.setattr(serve, "load_environment", lambda _: (BrokenRender, [example]))
    error = "Error: internal lab error; the request was not completed."
    for factual in (False, True):
        work = tmp_path / ("factual" if factual else "alien")
        work.mkdir()
        monkeypatch.chdir(work)
        log = work / "log"
        server = get_context("fork").Process(target=serve.serve, args=(directory, "1", work, log, factual))
        server.start()
        try:
            for _ in range(200):
                if (work / "lab.sock").is_socket():
                    break
                time.sleep(.01)
            client = Lab(".")
            client.workdir = Path(".")
            assert client.camera.photo("broken") == error
            assert json.loads((log / "remaining.json").read_text()) == {"experiments": 2, "images": 12}
            assert not list((log / "images").iterdir())
            image = client.camera.photo()
            assert image._id == 1
            assert image.zoom(0, 0, 512, 384) == error
            assert json.loads((log / "remaining.json").read_text()) == {"experiments": 2, "images": 11}
            client._connection.close()
            client = Lab(".")
            client.workdir = Path(".")
            assert client.bench.make("later") == "later"
            assert client.commit_laws([]).startswith("Hypotheses committed")
            client._connection.close()
        finally:
            server.join(2)
            if server.is_alive():
                server.kill()
                server.join(2)
        assert server.exitcode == 0


@pytest.mark.parametrize("stuck", [False, True])
def test_agent_ends_when_server_exits_or_stops_responding(tmp_path, monkeypatch, stuck):
    import subprocess
    import sys
    import time

    from alienlab import agent

    lab = tmp_path / "bench"
    lab.mkdir()
    (lab / "brief.yaml").write_text(yaml.safe_dump(BRIEF))
    monkeypatch.setattr(agent, "load_environment", lambda _: (Bench, [{"id": "bench/1"}]))
    out = tmp_path / "attempt"
    monkeypatch.setattr(sys, "argv", ["agent", str(lab), "--out", str(out), "--model", "test",
                                     "--base-url", "http://unused"])
    monkeypatch.setattr(agent, "PROGRAM_TIMEOUT", .2)
    monkeypatch.setattr(agent, "REQUEST_GRACE", .2)
    monkeypatch.setattr(agent, "SERVER_STOP_TIMEOUT", .2)
    monkeypatch.setattr(agent, "program_command", lambda _: [sys.executable, "-"])

    def query(self, messages):
        if not stuck:
            time.sleep(20)  # the agent must notice the loss while waiting on the provider
            pytest.fail("Agent kept waiting after the lab server exited")
        return [], [("1", "execute", {"code": "import time; time.sleep(20)"})], {}, "tool_calls"

    monkeypatch.setattr(agent.OpenAIChat, "query", query)
    popen = subprocess.Popen
    servers = []

    def launch(command, **kwargs):
        if command[1:3] == ["-m", "alienlab.serve"]:
            script = "import time, signal; "
            if stuck:
                pending = out / "log/request.pending"
                script += (f"open({str(pending)!r}, 'w').close(); "
                           "signal.signal(signal.SIGTERM, signal.SIG_IGN); ")
            script += "print('Ready: lab.sock', flush=True); time.sleep(" + ("20)" if stuck else ".6)")
            process = popen([sys.executable, "-c", script], **kwargs)
            servers.append(process)
            return process
        return popen(command, **kwargs)

    monkeypatch.setattr(agent.subprocess, "Popen", launch)
    try:
        agent.main()
        result = json.loads((out / "result.json").read_text())
        assert result["outcome"] == "infra_error"
        assert result["end_reason"] == ("server_unresponsive" if stuck else "server_exited")
        assert servers[0].poll() is not None
    finally:
        for server in servers:
            if server.poll() is None:
                server.kill()
                server.wait(timeout=2)


def test_evaluation_runner_kills_an_overdue_attempt(tmp_path, monkeypatch):
    from pathlib import Path
    import subprocess
    import sys

    from alienlab.core.loading import module_at

    runner = module_at(Path(__file__).resolve().parents[1] / "eval/run_eval.py")
    lab = tmp_path / "labs/test/bench"
    lab.mkdir(parents=True)
    (lab / "examples.yaml").touch()
    (lab / "brief.yaml").write_text(yaml.safe_dump(BRIEF))
    instances = tmp_path / "instances.txt"
    instances.write_text("bench 1\n")
    monkeypatch.setattr(runner, "RELEASE", tmp_path)
    monkeypatch.setattr(runner, "RUNS", tmp_path / "runs")
    monkeypatch.setattr(runner, "ROUND_SECONDS", 0)
    monkeypatch.setattr(runner, "ATTEMPT_MARGIN", .1)
    monkeypatch.setattr(runner, "device_command", lambda gpu: ("fake", []))
    monkeypatch.setattr(sys, "argv", ["run_eval", "--instances", str(instances), "--model", "test",
                                     "--run", "watchdog", "--gpus", "0"])
    popen = subprocess.Popen
    children = []

    def launch(command, **kwargs):
        process = popen([sys.executable, "-c", "import time; time.sleep(20)"], **kwargs)
        children.append(process)
        return process

    monkeypatch.setattr(runner.subprocess, "Popen", launch)
    try:
        with pytest.raises(SystemExit, match="1"):
            runner.main()
        assert children[0].wait(timeout=2) == -9
        run = tmp_path / "runs/watchdog"
        result = json.loads((run / "attempts/test/bench-1law/result.json").read_text())
        assert result["outcome"] == "infra_error"
        assert result["end_reason"] == "attempt_timeout"
        assert "\tinfra_error\tattempt_timeout\t" in (run / "status.tsv").read_text()
    finally:
        for child in children:
            if child.poll() is None:
                child.kill()
                child.wait(timeout=2)


@pytest.mark.parametrize("submission,expected", [
    ("intermediate", (1, 1, True)), ("aux_only", (1, 1, True)),
    ("some_points", (1, 1, True)), ("brief_point", (0, 0, False)), ("brief_only", (0, 0, False)), ("extra", (1, 1, False)),
])
def test_fixed_paths_for_combined_laws(tmp_path, monkeypatch, submission, expected):
    lab = tmp_path / "lab"
    (lab / "references").mkdir(parents=True)
    rules = ["conversion", "gain"]
    brief = BRIEF | {"variables": [BRIEF["variables"][0], BRIEF["variables"][1] | {"definition": "2*x"}]}
    (lab / "brief.yaml").write_text(yaml.safe_dump(brief))
    ratio = RATIO | {"points": [{"x": 2, "y": 4}, {"x": 1}]} if submission == "brief_point" else RATIO
    suite = {rule: {"dependence": [ratio], "heldout": [VALUE | {"abs_tol": .1}]} for rule in rules}
    (lab / "heldout.py").write_text(f"def tests(world, example):\n    return {suite!r}")
    example = {"id": "phys-test/2", "seed": 1, "shifts": dict.fromkeys(rules, {"factor": 2})}
    references = dict.fromkeys(rules, {"change": "doubled", "closest_alternative": "drift"})
    (lab / "references/phys-test.json").write_text(json.dumps({example["id"]: references}))
    monkeypatch.setattr(evaluate, "load_environment", lambda _: (Bench, [example]))
    hypotheses = [HYPOTHESIS | {"output": {"quantity": "intermediate", "unit": "m"},
                                "auxiliary": ["y = 2*x" if submission == "aux_only" else "y = intermediate"],
                                "evidence": ["exp_0001", "img_0001"]}] if submission != "brief_only" else []
    if submission == "some_points":
        # At x=2 the point supplies intermediate, so only record 1 runs there.
        # At x=1 record 1 obtains intermediate from the endorsing record 0.
        hypotheses[0].pop("auxiliary")
        hypotheses.append(HYPOTHESIS | {"inputs": {"intermediate": "m"}, "expression": "intermediate"})
        ratio = RATIO | {"points": [{"x": 2, "intermediate": 4}, {"x": 1}]}
        for tests in suite.values():
            tests["dependence"] = [ratio]
        (lab / "heldout.py").write_text(f"def tests(world, example):\n    return {suite!r}")
    attempt = tmp_path / "attempts/model/attempt"
    (attempt / "log").mkdir(parents=True)
    (attempt / "result.json").write_text(json.dumps(dict(directory=str(lab), env="phys-test", model="model",
        example=example["id"], hypotheses=hypotheses, outcome="committed")))
    (attempt / "log/views.jsonl").write_text(json.dumps({"image_id": "img_0001"}))
    (attempt / "log/trajectory.jsonl").write_text('\n'.join(map(json.dumps, [
        {"experiment": "exp_0001", "op": "bench.make"}, {"source_experiment": "exp_0001",
        "return": {"image_id": "img_0001"}}])))
    record = {"hypothesis": 0, "varies_or_measures": True, "separates": True,
              "observations": [{"experiment": "exp_0001", "image": "img_0001", "feature": "pointer at 4"}]}
    monkeypatch.setattr(evaluate, "judge", lambda *args: {"changes": []})
    monkeypatch.setattr(evaluate, "image_verdict", lambda *args, process: process({
        "laws": dict.fromkeys(rules, [record]), "any_extra": submission == "extra",
        "quote": "doubled gain" if submission == "extra" else ""}))
    score = json.loads(evaluate.score_episode(attempt, tmp_path / "scores").read_text())
    assert tuple(score[k] for k in ("coverage", "grounded", "complete")) == expected
    assert score["pred_acc"] == 1
    row = score["laws"]["gain"]["heldout"][0]
    assert (row["prediction"], row["reference"], row["residual"], row["abs_tol"]) == (4, 4, 0, .1)
    if submission == "intermediate":
        assert row["points"] == [{"inputs": {"x": 2}, "prediction": 4, "primary": [0], "auxiliary": [[0, 0]]}]


def test_summary_pairs_labs_across_levels(tmp_path, monkeypatch):
    import sys
    from pathlib import Path
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "eval"))
    from summarize import summarize

    run = tmp_path / "sample"
    for model in ("a", "b"):
        for lab in ("phys-x", "chem-x"):
            for level in (1, 2):
                attempt = run / "attempts" / model / f"{lab}-{level}law"
                attempt.mkdir(parents=True)
                s = dict(outcome="committed", model=model, source=str(attempt), example=f"{lab}/{level}",
                         env=lab, factual=False, subject=lab.split("-")[0], level=["Easy", "2-Law"][level-1])
                (attempt / "result.json").write_text(json.dumps(s))
                destination = run / "scores-m2" / attempt.relative_to(run)
                destination.mkdir(parents=True)
                val = .25 * (model == "a") + .5 * (level == 1)
                (destination / "score.json").write_text(json.dumps(s | dict.fromkeys(
                    ["coverage", "grounded", "complete", "any_extra", "pred_acc", "law_f1", "joint_f1", "solved"], val)))
    results = summarize(run, scores_dir="scores-m2")["a"]["alien"]
    assert results["scores"]["overall"]["All"]["Executable coverage"] == .5
    assert set(results["scores"]["level"]) == {"1-Law", "2-Law"}
    assert results["paired"]["a minus b"]["All"]["ci"]["Executable coverage"] == [.25, .25]


def test_deepseek_judge_retries_and_accounts_for_both_replies(tmp_path, monkeypatch):
    import argparse
    monkeypatch.setenv("ALIENLAB_JUDGE_API_KEY", "fixture-token")
    config = evaluate.JudgeConfig.from_args(argparse.Namespace(judge_profile="deepseek"))
    replies = iter(["{}", '{"reading": 2}'])
    bodies = []

    def post(url, body, headers, log):
        assert url == "https://api.deepseek.com/chat/completions"
        bodies.append(body)
        return {"model": "deepseek-flash", "system_fingerprint": "version", "created": 1796536034,
                "choices": [{"message": {"content": next(replies)}}],
                "usage": {"prompt_cache_hit_tokens": 2, "prompt_cache_miss_tokens": 2,
                          "completion_tokens": 3, "total_tokens": 7}}

    monkeypatch.setattr(evaluate, "post", post)
    usage = {}
    assert evaluate.judge("read image", tmp_path, config, "lab", usage, {"img_1": {}}, lambda _: "jpeg",
                          process=lambda v: v["reading"]) == 2
    assert bodies[0] == bodies[1]
    assert bodies[0]["reasoning_effort"] == "max" and bodies[0]["thinking"] == {"type": "enabled"}
    assert bodies[0]["response_format"] == {"type": "json_object"} and bodies[0]["max_tokens"] == 393216
    assert "provider" not in bodies[0]
    assert "prompt_cache_key" not in bodies[0]
    assert bodies[0]["messages"][0]["content"][-1]["image_url"]["url"] == "data:image/jpeg;base64,jpeg"
    assert usage["tokens"] == {"estimated_cost_cny": pytest.approx(.00002808), "total_tokens": 14,
                               "prompt_cache_hit_tokens": 4, "prompt_cache_miss_tokens": 4, "completion_tokens": 6}
    for i in (1, 2):
        meta = json.loads((tmp_path / f"usage.try{i}.json").read_text())
        assert meta["model"] == "deepseek-flash" and meta["usage"]["system_fingerprint"] == "version"


def test_j3_extra_records_and_discount(tmp_path, monkeypatch):
    from alienlab import extra_claims

    hs = [HYPOTHESIS | {"law": text} for text in ("changed gain", "unchanged slope", "new phase", "second cause")]
    old = {"active": 2, "laws": {"gain": {"grounded": True, "endorsements": [{"hypothesis": 0}]},
                                 "offset": {"grounded": True, "endorsements": []}},
           "hypotheses": 4, "changes": [], "any_extra": False, "scoring_wall_seconds": 1}
    indices = extra_claims.candidates(old, hs)
    assert indices == [1, 2, 3]
    rows = [{"hypothesis": i, "verdict": v, "quote": q, "reason": "fixture"} for i, v, q in
            ((1, "correct", ""), (2, "false", "new phase"), (3, "unsupported", "second cause"))]
    with pytest.raises(ValueError, match="quotation in record 2"):
        extra_claims.decisions({"records": [rows[0], rows[1] | {"quote": "second cause"}, rows[2]]}, indices, hs)
    with pytest.raises(ValueError, match="every candidate"):
        extra_claims.decisions({"records": rows[:2]}, indices, hs)
    monkeypatch.setattr(extra_claims, "adjudicate", lambda *_: extra_claims.decisions({"records": rows}, indices, hs))
    score = extra_claims.apply_j3(old, {"hypotheses": hs}, tmp_path, tmp_path, tmp_path, None)
    assert (score["judge_protocol"], score["complete"], score["extra_records"],
            score["record_discounted_recovery"]) == ("J3", False, 2, 0.5)
    assert extra_claims.candidates(score, hs) == [0, 1, 2, 3]


def test_j31_charges_distinct_clause_and_preserves_stock_flag():
    from alienlab.extra_claims_j31 import review_decisions

    hs = [HYPOTHESIS | {"law": text} for text in
          ("curved gain and drift", "drift also moves the pointer", "real conductivity differs")]
    previous = [{"hypothesis": i, "verdict": "false", "quote": h["law"], "reason": "extra claim"}
                for i, h in enumerate(hs)]
    score = {"env": "demo", "laws": {"gain": {}}, "changes": []}
    stock = dict(rule="conductivity", quote=hs[2]["law"], simulator="fixed resistance",
                 real_science="geometry-dependent resistance", basis="Fourier conduction",
                 assessment="stock_simplification")
    rows = [dict(hypothesis=0, kind="independent_false", quote="drift", target="gain",
                 reason="The zero-input reading isolates drift and stays fixed.", original_charge_stands=True),
            dict(hypothesis=1, kind="dependent", depends_on=0, quote="", reason="Uses record 0.",
                 original_charge_stands=False),
            dict(hypothesis=2, kind="comparator", quote="", comparisons=[stock],
                 reason="The material comparison is valid.", original_charge_stands=False)]
    reviewed, flags = review_decisions({"records": rows}, previous, hs, score)
    assert [r["verdict"] for r in reviewed] == ["false", "correct", "correct"]
    assert flags == [dict(stock, lab="demo", hypothesis=2)]
    rows[0].update(quote="curved gain")
    score["changes"] = [dict(hypothesis=0, law="gain", change="curved gain")]
    reviewed, _ = review_decisions({"records": rows}, previous, hs, score)
    assert reviewed[0]["kind"] == "active_form" and not reviewed[0]["original_charge_stands"]
    stock.update(assessment="false_in_real_science")
    reviewed, flags = review_decisions({"records": rows}, previous, hs, score)
    assert reviewed[2]["verdict"] == "correct" and not flags
    rows[2].update(kind="false_comparator", quote=hs[2]["law"], original_charge_stands=True)
    assert review_decisions({"records": rows}, previous, hs, score)[0][2]["verdict"] == "false"
    stock["basis"] = ""
    with pytest.raises(ValueError, match="scientific basis"):
        review_decisions({"records": rows}, previous, hs, score)


PARTICIPATION = json.loads((Path(__file__).parent / "fixtures/participation.json").read_text())


def test_participation_through_own_auxiliary_relations():
    own = {"primary": [], "auxiliary": [[1, 0], [1, 2]]}
    assert evaluate.participates(1, own) and not evaluate.participates(0, own)
    assert evaluate.participates(0, {"primary": [0], "auxiliary": [[1, 0]]})
    assert not evaluate.participates(1, {"primary": [0], "auxiliary": [[1, 0]]})
    assert evaluate.participates(1, {"primary": [], "auxiliary": [[0, 0], [1, 0]]})


@pytest.mark.parametrize("case", PARTICIPATION, ids=[c["id"] for c in PARTICIPATION])
def test_archived_attempts_grounded_through_own_auxiliary_relations(case):
    law = json.loads(json.dumps(case["law"]))
    evaluate.ground(law)
    assert law["covered"] and law["grounded"] is case["grounded"]
    score = {"laws": {"law": json.loads(json.dumps(case["law"]))}}
    assert evaluate.regrade(score)["grounded"] == float(case["grounded"])


@pytest.mark.parametrize("name", ["v", "band", "record"])
def test_missing_and_explicit_none_in_control_branches(name):
    brief = BRIEF | {"variables": BRIEF["variables"] + [{"name": name, "kind": "control"}]}
    relation = HYPOTHESIS | {"expression": f"x if {name} else 2*x"}
    model = Relations([relation], brief)
    for point in ({"x": 2}, {"x": 2, name: None}):
        assert model.predict("y", point) == (4., {("hypothesis", 0)})
    assert model.predict("y", {"x": 2, name: 1}) == (2., {("hypothesis", 0)})
    assert Relations([relation], BRIEF).predict("y", {"x": 2}) == (None, set())
    assert Relations([HYPOTHESIS], BRIEF).predict("y", {"x": None}) == (None, set())


def test_validate_controls_at_every_point():
    groups = {"dependence": [RATIO], "heldout": [VALUE]}
    for group, test, points, index in (("dependence", RATIO, [{"x": 2}, {}], 2),
                                       ("heldout", VALUE, [{}], 1)):
        with pytest.raises(ValueError, match=rf"point {index} missing brief controls .*x"):
            validate_suite({"gain": groups | {group: [test | {"points": points}]}}, {"gain"}, BRIEF)
    validate_suite({"gain": groups | {"heldout": [VALUE | {"points": [{"x": None}]}]}}, {"gain"}, BRIEF)


def test_calibrated_reference_uses_brief_quantity_at_each_point():
    test = VALUE | {"reference": 2., "reference_divisor": 2.}
    points = []
    assert Relations([HYPOTHESIS], BRIEF).run_test(test, points=points) == (True, 2., {("hypothesis", 0)})
    assert points[0]["prediction"] == 4.
    with pytest.raises(ValueError, match="reference_divisor"):
        validate_suite({"gain": {"dependence": [RATIO], "heldout": [test | {"reference_divisor": 0}]}},
                       {"gain"}, BRIEF)
