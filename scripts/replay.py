"""Replay the Python programs in a trace against a fresh lab and compare laboratory events."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "eval"))
from alienlab import agent
from run_eval import device_command


def events(folder):
    return [event for line in (folder / "trajectory.jsonl").read_text().splitlines()
            if (event := json.loads(line))["op"] != "view_image"]


def image_hashes(folder):
    return {p.name: sha256(p.read_bytes()).hexdigest() for p in folder.glob("*.png")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--labs", type=Path, default=ROOT / "labs")
    parser.add_argument("--gpu", required=True, help="Physical NVIDIA index or UUID")
    parser.add_argument("--out", type=Path, required=True, help="New directory for the replay")
    parser.add_argument("--original-pngs", type=Path, help="Compare PNG hashes when lossless originals are available")
    args = parser.parse_args()
    result = json.loads((args.trace / "result.json").read_text())
    lab = args.labs.resolve() / Path(result["directory"]).parent.name / result["env"]
    uuid, prefix = device_command(args.gpu)
    out = args.out.absolute()
    work, log = out / "work", out / "log"
    work.mkdir(parents=True)
    log.mkdir()
    shutil.copyfile(ROOT / "alienlab/alienlab_client.py", work / "alienlab_client.py")
    shutil.copyfile(args.trace / "TASK.md", work / "TASK.md")
    cmd = [*prefix, sys.executable, "-m", "alienlab.serve", str(lab), "--example", result["example"],
           "--workdir", str(work), "--log-dir", str(log)]
    with (out / "server.log").open("w") as stream:
        server = subprocess.Popen(cmd, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT,
                                  env={**os.environ, "CUDA_DEVICE_ORDER": "PCI_BUS_ID", "CUDA_VISIBLE_DEVICES": uuid})
        try:
            start = time.monotonic()
            while "Ready: " not in (out / "server.log").read_text():
                if server.poll() is not None or time.monotonic() - start > agent.SERVER_STARTUP_TIMEOUT:
                    raise RuntimeError("Lab startup failed. See server.log")
                time.sleep(.2)
            tools = agent.Tools(work, log)
            with (out / "programs.log").open("w") as output:
                for line in (args.trace / "programs.jsonl").read_text().splitlines():
                    text, _ = tools.execute(json.loads(line)["code"])
                    print(text, file=output, flush=True)
        finally:
            if server.poll() is None:
                server.terminate()
            try:
                server.wait(timeout=agent.SERVER_STOP_TIMEOUT)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()
    actual, expected = events(log), events(args.trace)
    if actual != expected:
        first = next((i for i, (a, b) in enumerate(zip(actual, expected)) if a != b), min(len(actual), len(expected)))
        raise SystemExit(f"Mismatch at lab event {first + 1} ({len(actual)} events, expected {len(expected)})")
    print(f"{len(actual)} laboratory events match")
    if args.original_pngs:
        original = image_hashes(args.original_pngs)
        if image_hashes(log / "images") != original:
            raise SystemExit("PNG names or SHA-256 digests differ")
        print(f"{len(original)} PNG hashes match")


if __name__ == "__main__":
    main()
