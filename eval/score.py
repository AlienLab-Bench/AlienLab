"""Score a run with the release scorer and the configured judge."""
import argparse
import os
from pathlib import Path
import sys

from run_eval import RELEASE, RUNS, UNSCORED, read_result
sys.path.insert(0, str(RELEASE))
from alienlab.evaluate import JudgeConfig, add_judge_options


def kept(name, keep):
    """Keep standard and factual attempts when the instance or its lab is listed."""
    instance = name.removesuffix("-factual")
    return instance in keep or instance.rsplit("-", 1)[0] in keep


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run")
    parser.add_argument("--scores-dir", type=Path, help="Output path relative to run (default: scores-j31 with --j31, scores-j3 with --j3, scores otherwise)")
    parser.add_argument("--legacy-scores", type=Path, help="Reuse the run's archived text judge in this directory")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--keep", type=Path, help="Score only the attempts of the labs or instances listed in this file "
                        "(one per line, e.g. phys-work-energy or phys-work-energy-2law; # starts a comment)")
    parser.add_argument("--j31", action="store_true", help="Review extra claims and stock comparators")
    parser.add_argument("--j3-scores", type=Path, help="Reuse the initial extra-claim archive for final review")
    parser.add_argument("--j3", action="store_true", help="Adjudicate extra claims")
    parser.add_argument("--j2-scores", type=Path, help="Reuse grounding scores for extra claims")
    add_judge_options(parser)
    args = parser.parse_args()
    if Path(args.run).name != args.run or args.run in ("", ".", "..") or args.workers < 1:
        parser.error("Supply a run name and a positive worker count.")

    run = RUNS / args.run
    scores_dir = args.scores_dir or Path("scores-j31" if args.j31 else "scores-j3" if args.j3 or args.j2_scores else "scores")
    episodes = sorted(path.parent for path in (run / "attempts").glob("*/*/result.json")
                      if read_result(path.parent)["outcome"] not in UNSCORED)
    if args.keep:
        keep = {line.split("#")[0].strip() for line in args.keep.read_text().splitlines()} - {""}
        episodes = [e for e in episodes if kept(e.name, keep)]
    if not episodes:
        parser.error(f"No scorable attempts in {run}")
    config = JudgeConfig.from_args(args)
    key_args = (["--judge-api-key-file", str(config.key_file.absolute())] if config.key_file else
                ["--judge-api-key-env", config.key_env or "ALIENLAB_JUDGE_API_KEY"])
    os.chdir(RELEASE)
    os.execv(sys.executable, [sys.executable, "-m", "alienlab.evaluate", "score",
                             *map(str, episodes), "--out", str(run / scores_dir), "--workers", str(args.workers),
                             *(["--legacy-scores", str(run / args.legacy_scores)] if args.legacy_scores else []),
                             "--judge-profile", config.profile, "--judge-model", config.model, "--judge-base-url", config.base_url,
                             *(["--j31"] if args.j31 else []),
                             *(["--j3-scores", str(run / args.j3_scores)] if args.j3_scores else []),
                             *(["--j3"] if args.j3 else []),
                             *(["--j2-scores", str(run / args.j2_scores)] if args.j2_scores else []), *key_args])


if __name__ == "__main__":
    main()
