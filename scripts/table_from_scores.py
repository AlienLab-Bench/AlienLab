"""Print Table 2 percentages for the supplied AlienLab traces."""
import argparse
import csv
import json
from pathlib import Path
import sys


RELEASES = {
    "GPT-6.3-Astra": "2026-12",
    "GPT-6.2-Astra": "2026-11",
    "Gemini 4 Neon": "2026-11",
    "GPT-6.2-Sol": "2026-11",
    "Fable 5.2": "2026-11",
    "Opus 5.5": "2026-09",
    "GPT-6.1-Terra": "2026-10",
    "Gemini 4 Hydrogen": "2026-11",
    "Sonnet 5.5": "2026-09",
    "Qwen4-Max": "2026-11",
    "GPT-6-Luna": "2026-09",
    "DeepSeek-V4.1-Flash-1214": "2026-12",
    "Qwen4-35B-A3B": "2026-12",
    "Kimi K3.1 Pro": "2026-10",
    "DeepSeek-V4.1-Flash-1017": "2026-10",
    "GLM-5.3-Flash": "2026-08",
    "Qwen3.8-27B": "2026-08",
    "Qwen3.5-35B-A3B": "2026-02",
    "Gemma 4 31B": "2026-04",
    "Qwen3.5-9B": "2026-03",
}


def percent(values):
    return round(100 * sum(values) / len(values), 1) if values else None


def metrics(scores):
    def complete(group):
        return percent([bool(s["complete"]) for s in group])

    return [
        *(complete(s for s in scores if s["attempt"].startswith(subject))
          for subject in ("phys", "chem", "bio", "earth")),
        *(complete(s for s in scores if s["attempt"].endswith(f"-{level}law"))
          for level in (1, 2, 3)),
        *(percent([s.get(field) or 0 for s in scores]) for field in ("pred_acc", "coverage", "grounded")),
        percent([bool(s.get("any_extra")) for s in scores]),
        complete(scores),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("traces", type=Path)
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["Model", "Release", "Phys.", "Chem.", "Bio.", "Earth", "1-Law", "2-Law", "3-Law",
                     "PredAcc", "Coverage", "Grounded", "False Claim", "Complete"])
    rows = {}
    for folder in args.traces.iterdir():
        scores = [json.loads(p.read_bytes()) for p in sorted(folder.glob("*/score.json"))]
        if scores:
            rows[scores[0]["model"]] = metrics(scores)
    for model, date in RELEASES.items():
        if model in rows:
            writer.writerow([model, date, *("--" if v is None else f"{v:.1f}" for v in rows[model])])


if __name__ == "__main__":
    main()
