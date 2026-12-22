"""Summarize saved AlienLab attempts and scores as Markdown or JSON."""
import argparse
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path
from statistics import mean, median

import numpy as np

from run_eval import RUNS, UNSCORED, LEVELS

PRIMARY = {"Executable coverage": "coverage", "Grounded recovery": "grounded", "Complete": "complete",
           "Record-discounted recovery": "record_discounted_recovery", "Any extra claim ↓": "any_extra", "PredAcc": "pred_acc"}
SECONDARY = {"LawF1": "law_f1", "JointF1": "joint_f1", "Solved": "solved"}
METRICS = PRIMARY | SECONDARY
TOKEN_FIELDS = ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_tokens")


def stats(values):
    present = [value for value in values if value is not None]
    if not present:
        return {"n": 0}
    return {"n": len(present), "total": sum(present), "mean": mean(present), "median": median(present)}


def estimates(rows):
    """One multinomial draw per subject. Each sampled lab carries all its levels."""
    metrics = {name: k for name, k in METRICS.items() if k in rows[0]}
    labs = sorted({(r["subject"], r["env"]) for r in rows})
    rng = np.random.default_rng(42851)
    weights = np.ones((10001, len(labs)))
    for subject in sorted({s for s, lab in labs}):
        indices = [i for i, (s, _) in enumerate(labs) if s == subject]
        weights[1:, indices] = rng.multinomial(len(indices), [1 / len(indices)] * len(indices), size=10000)
    lab_index = {lab: i for i, lab in enumerate(labs)}
    counts = np.zeros(len(labs))
    totals = np.zeros((len(labs), len(metrics)))
    for row in rows:
        i = lab_index[row["subject"], row["env"]]
        counts[i] += 1
        totals[i] += [row[k] for k in metrics.values()]
    n = (weights @ counts)[:, None]
    draws = (weights @ totals) / n
    low, high = np.nanpercentile(draws[1:], [2.5, 97.5], axis=0)
    return {"n": len(rows), "labs": len(labs), "valid_commits": sum(r.get("valid_commit", False) for r in rows),
            **{name: draws[0, i] for i, name in enumerate(metrics)},
            "ci": {name: [low[i], high[i]] for i, name in enumerate(metrics)}}


def strata(scores):
    for scope in ("overall", "level", "subject"):
        groups = defaultdict(list)
        for row in scores:
            groups["All" if scope == "overall" else row[scope]].append(row)
        for label, rows in sorted(groups.items()):
            yield scope, label, rows


def paired(left, right, key):
    others = {key(r): r for r in right}
    differences = []
    for a in left:
        b = others.get(key(a))
        if b is not None:
            differences.append(a | {k: float(a[k]) - b[k] for k in METRICS.values() if k in a and k in b})
    return differences


def summarize(directory, scores_dir=Path("scores")):
    attempts, scores = {}, {}
    attempts.update({p.parent: json.loads(p.read_text()) for p in (directory / "attempts").glob("*/*/result.json")})
    for path in (directory / scores_dir).glob("*/*/*/score.json"):
        score = json.loads(path.read_text())
        source = Path(score["source"])
        if source in attempts and attempts[source]["outcome"] not in UNSCORED:
            score["level"] = LEVELS[score["level"].lower()] + "-Law"
            score.setdefault("valid_commit", score["outcome"] == "committed")
            scores[source] = score
    if len({("coverage" in s, s.get("judge_protocol") if s.get("judge_protocol") in ("J3", "J3.1") else None) for s in scores.values()}) > 1:
        raise ValueError("Select scores from the same scoring protocol.")
    summary = {}
    for model in sorted({result["model"] for result in attempts.values()}):
        for factual in (False, True):
            group = {path: result for path, result in attempts.items()
                     if result["model"] == model and result.get("factual", False) == factual}
            if not group:
                continue
            finished = [result for result in group.values() if result["outcome"] not in UNSCORED]
            scored = [scores[path] for path in group if path in scores]
            outcomes = Counter(result["outcome"] + (f"/{result['end_reason']}" if result.get("end_reason") else "")
                               if result["outcome"] == "budget_exhausted" else result["outcome"]
                               for result in group.values())
            cache_turns = [result["prompt_cache"] for result in finished if "prompt_cache" in result]
            cache = {key: sum(row[key] for row in cache_turns)
                     for key in ("turns", "turns_with_usage", "input_tokens", "cached_input_tokens")}
            cache["n"] = sum(row["turns_with_usage"] > 0 for row in cache_turns)
            cache["rate"] = cache["cached_input_tokens"] / cache["input_tokens"] if cache["input_tokens"] else None
            record = {
                "n": len(group), "finished": len(finished), "scored": len(scored),
                "outcomes": dict(sorted(outcomes.items())), "cache": cache,
                "rounds": stats(r.get("rounds") for r in finished),
                "experiments": stats((r.get("counts") or {}).get("experiments") for r in finished),
                "images": stats((r.get("counts") or {}).get("images") for r in finished),
                "wall_seconds": stats(r.get("wall_seconds") for r in finished),
                "tokens": {key: stats(r.get("tokens", {}).get(key) for r in finished) for key in TOKEN_FIELDS},
                "judge_images": stats(s.get("judge_usage", {}).get("images", 0) for s in scored),
                "judge_seconds": stats(s.get("judge_usage", {}).get("wall_seconds", 0) for s in scored),
                "scoring_wall_seconds": stats(s.get("scoring_wall_seconds") for s in scored),
                "judge_tokens": {key: stats(s.get("judge_usage", {}).get("tokens", {}).get(key, 0) for s in scored)
                                 for key in ("prompt_tokens", "completion_tokens", "total_tokens")},
            }
            if any("extra_judge_usage" in s for s in scored):
                usage = [s["extra_judge_usage"] for s in scored]
                record["extra_judge"] = {k: stats(u.get(k, 0) for u in usage)
                                         for k in ("requests", "tries", "images")}
                record["extra_judge"]["added_seconds"] = stats(s["j3_added_seconds"] for s in scored)
            if scored and "j31_judge_usage" in scored[0]:
                usage = [s["j31_judge_usage"] for s in scored]
                record["j31_judge"] = {k: stats(u.get(k, 0) for u in usage)
                                       for k in ("requests", "tries", "images")}
                record["j31_judge"]["added_seconds"] = stats(s["j31_added_seconds"] for s in scored)
            if factual:
                record["no_change"] = stats(s["no_change"] for s in scored)
                record["any_extra"] = stats(s.get("any_extra", s["claimed"] > 0) for s in scored)
                record["extra_records"] = stats(s.get("extra_records") for s in scored)
                record["valid_commits"] = sum(s.get("valid_commit", s["outcome"] == "committed") for s in scored)
            else:
                record["scores"] = {}
                for scope, label, rows in strata(scored):
                    record["scores"].setdefault(scope, {})[label] = estimates(rows)
                record["paired"] = {}
                for a, b in combinations(sorted({r["level"] for r in scored}), 2):
                    diff = paired([r for r in scored if r["level"] == a], [r for r in scored if r["level"] == b],
                                  lambda r: r["env"])
                    if diff:
                        record["paired"][f"{a} minus {b}"] = {"All": estimates(diff)}
            summary.setdefault(model, {})["factual" if factual else "alien"] = record
    for a, b in combinations(sorted(summary), 2):
        alien = [s for s in scores.values() if not s["factual"]]
        diff = paired([s for s in alien if s["model"] == a], [s for s in alien if s["model"] == b],
                      lambda r: r["example"])
        if diff:
            summary[a]["alien"]["paired"][f"{a} minus {b}"] = {
                label: estimates(rows) for _, label, rows in strata(diff)}
    return summary


def table(headers, rows):
    return "\n".join("| " + " | ".join(map(str, row)) + " |"
                     for row in (headers, ["---"] * len(headers), *rows))


def markdown(summary):
    def pct(value):
        return f"{value:.1%}" if value is not None else "—"

    def cell(stat, field):
        return f"{stat[field]:,.1f} ({stat['n']})" if stat["n"] else "—"

    score_rows, outcome_rows, budget_rows, token_rows, cache_rows, factual_rows = [], [], [], [], [], []
    secondary_rows, paired_rows, cost_rows, extra_cost_rows, j31_cost_rows = [], [], [], [], []
    def interval(est, key):
        if key not in est:
            return "—"
        lo, hi = est["ci"][key]
        return f"{100*est[key]:.1f} [{100*lo:.1f}, {100*hi:.1f}]"
    for model, worlds in summary.items():
        for world, row in worlds.items():
            for groups in row.get("scores", {}).values():
                for label, est in groups.items():
                    score_rows.append([model, label, est["n"], est["valid_commits"],
                                       *(interval(est, k) for k in PRIMARY)])
                    secondary_rows.append([model, label, *(interval(est, k) for k in SECONDARY)])
            for comparison, groups in row.get("paired", {}).items():
                for label, est in groups.items():
                    paired_rows.append([model, comparison, label, est["n"], *(interval(est, k) for k in PRIMARY)])
            if row["scored"]:
                cost_rows.append([model, world, *(cell(row["judge_tokens"][k], "mean") for k in
                                  ("prompt_tokens", "completion_tokens")), cell(row["judge_images"], "mean"),
                                  cell(row["judge_seconds"], "mean")])
            if "extra_judge" in row:
                extra_cost_rows.append([model, world, *(cell(row["extra_judge"][k], "mean") for k in
                                       ("requests", "tries", "images", "added_seconds"))])
            if "j31_judge" in row:
                j31_cost_rows.append([model, world, *(cell(row["j31_judge"][k], "mean") for k in
                                     ("requests", "tries", "images", "added_seconds"))])
            outcomes = ", ".join(f"{key} {count}" for key, count in row["outcomes"].items())
            outcome_rows.append([model, world, row["n"], row["scored"], outcomes])
            budget_rows.append([model, world, *(cell(row[key], "median") for key in ("rounds", "experiments", "images"))])
            token_rows.append([model, world, cell(row["wall_seconds"], "mean"),
                               *(cell(row["tokens"][key], "mean") for key in TOKEN_FIELDS)])
            cache = row["cache"]
            if cache["turns"]:
                cache_rows.append([model, world, cache["n"], f"{cache['turns_with_usage']}/{cache['turns']}",
                                   f"{cache['cached_input_tokens']:,}" if cache["turns_with_usage"] else "—",
                                   f"{cache['input_tokens']:,}" if cache["turns_with_usage"] else "—", pct(cache["rate"])])
            if world == "factual" and row["scored"]:
                extra = row["extra_records"]
                factual_rows.append([model, row["scored"], row["valid_commits"], pct(row["no_change"]["mean"]),
                                     pct(row["any_extra"]["mean"]), f"{extra['mean']:.2f}" if extra["n"] else "—"])

    sections = [
        ("Scores in % [95% laboratory bootstrap interval]", ("Model", "Group", "Attempts", "Valid commits", *PRIMARY), score_rows),
        ("Secondary scores in % [95% interval]", ("Model", "Group", *SECONDARY), secondary_rows),
        ("Paired differences in percentage points [95% interval]", ("Model", "Contrast", "Group", "Pairs", *PRIMARY), paired_rows),
        ("Mean grounding image-judge cost per scored attempt", ("Model", "World", "Input tokens", "Output tokens", "Images", "Seconds"), cost_rows),
        ("Additional final review cost per scored attempt", ("Model", "World", "Calls", "Tries", "Images", "Added seconds"), j31_cost_rows),
        ("Additional extra-claim cost per scored attempt", ("Model", "World", "Calls", "Tries", "Images", "Added seconds"), extra_cost_rows),
        ("Outcomes", ("Model", "World", "Results", "Scored", "Outcomes"), outcome_rows),
        ("Median budget used", ("Model", "World", "Rounds (n)", "Experiments (n)", "Images (n)"), budget_rows),
        ("Mean wall time and tokens", ("Model", "World", "Seconds (n)", "Input (n)", "Cached input (n)",
                                       "Output (n)", "Reasoning (n)"), token_rows),
        ("Prompt cache from turn 2", ("Model", "World", "Attempts", "Turns with usage", "Cached", "Input", "Rate"), cache_rows),
        ("Factual controls", ("Model", "Scored", "Valid commits", "No change (valid empty commit)", "Any extra claim",
                              "Charged extra records per attempt"), factual_rows),
    ]
    return "\n\n".join(f"## {title}\n\n{table(headers, rows)}" for title, headers, rows in sections if rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run")
    parser.add_argument("--scores-dir", type=Path, default=Path("scores"))
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()
    if Path(args.run).name != args.run or args.run in ("", ".", ".."):
        parser.error("Supply a run name.")
    summary = summarize(RUNS / args.run, scores_dir=args.scores_dir)
    if not summary:
        parser.error(f"No attempt results for {args.run}")
    print(json.dumps(summary, indent=2) if args.format == "json" else markdown(summary))


if __name__ == "__main__":
    main()
