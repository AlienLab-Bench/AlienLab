"""Judge-specific additions to the stage instructions and vote thresholds, chosen by the judge profile
("prompt_variant", "votes" in judges.json). Profiles without them (Sol, Opus) get exactly the base prompts."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from alienlab.judge_variants import VARIANTS


def _profile(config):
    from alienlab.evaluate import JUDGES
    return JUDGES["profiles"][config.profile]


def extra(config, stage, no_active_laws=False):
    """Text appended to the stage instruction (before the evidence) for this judge, or ''. For extra claims on an instance
    without active laws the variant's "j3_factual" text is appended as well."""
    variant = config if isinstance(config, str) else _profile(config).get("prompt_variant")
    entry = VARIANTS.get(variant, {}) if variant else {}
    text = entry.get(stage, "") + (entry.get("j3_factual", "") if stage == "j3" and no_active_laws else "")
    return ("\n" + text.strip("\n")) if text else ""


def votes(config, stage):
    """(runs, threshold): a record is charged when at least `threshold` of `runs` replies charge it."""
    v = _profile(config).get("votes", {}).get(stage, 1)
    k, t = (v, v // 2 + 1) if isinstance(v, int) else v
    return int(k), int(t)


def majority(call, k, rows_of=lambda out: out, threshold=None):
    """Run k votes and charge a record if at least threshold votes mark it false or unsupported.
    The default threshold is a strict majority. Return the merged rows and all vote outputs."""
    if k == 1:
        out = call(0)
        return out, [out]
    with ThreadPoolExecutor(k) as pool:
        outs = list(pool.map(call, range(k)))
    tables = [{r["hypothesis"]: r for r in rows_of(o)} for o in outs]
    merged = []
    for row in rows_of(outs[0]):
        i = row["hypothesis"]
        charged = [t[i] for t in tables if i in t and t[i]["verdict"] != "correct"]
        clear = [t[i] for t in tables if i in t and t[i]["verdict"] == "correct"]
        if len(charged) >= (threshold if threshold is not None else k // 2 + 1):
            kind = Counter(r["verdict"] for r in charged).most_common(1)[0][0]
            merged.append(next(r for r in charged if r["verdict"] == kind))
        else:
            merged.append(clear[0] if clear else row)
    return merged, outs


def check_j31(variant_or_config, rows, flags_or_laws, laws=None):
    """Consistency check for judges whose variant asks for it: active_form must name an active rule as target, and
    an instance without active laws has no active_form. A violating reply is re-asked like any invalid reply."""
    flags = None
    if laws is None:
        laws = flags_or_laws
    else:
        flags = flags_or_laws
    result = rows if flags is None else (rows, flags)
    if not isinstance(variant_or_config, str):
        variant_or_config = _profile(variant_or_config).get("prompt_variant")
    if not VARIANTS.get(variant_or_config, {}).get("validate_j31"):
        return result
    for r in rows:
        if r.get("kind") == "active_form" and (not laws or r.get("target") not in laws):
            raise ValueError(f"active_form for record {r['hypothesis']} needs an active rule as target, got {r.get('target')!r}")
    return result


def stage_config(config, stage):
    """The judge configuration for one stage: a profile may route a stage to another profile
    ("stage_profiles": {"j3": "qwen4-xhigh"}), e.g. to change decoding settings for that stage only."""
    name = _profile(config).get("stage_profiles", {}).get(stage)
    if not name:
        return config
    from dataclasses import replace
    return replace(config, profile=name)


def merge_image_votes(runs, rules, threshold):
    """Combine k image-judge replies (each validated separately): a (law, record) endorsement is kept when at
    least `threshold` replies make it, and is supported when at least `threshold` replies support it; the kept row is
    one whose support matches. any_extra follows the same threshold, with a quote from a reply that set it."""
    from collections import defaultdict
    merged = {}
    for rule in rules:
        by = defaultdict(list)
        for _, lv in runs:
            for e in lv[rule]["endorsements"]:
                by[e["hypothesis"]].append(e)
        keep = []
        for h, rows in sorted(by.items()):
            if len(rows) < threshold:
                continue
            sup = sum(bool(r["supported"]) for r in rows) >= threshold
            pick = next((r for r in rows if bool(r["supported"]) == sup), None)
            keep.append(pick if pick is not None else dict(rows[0], supported=sup))
        merged[rule] = keep
    extras = [d for d, _ in runs if d["any_extra"]]
    decision = extras[0] if len(extras) >= threshold else next(d for d, _ in runs if not d["any_extra"])
    return {k: decision[k] for k in ("any_extra", "quote")}, merged
