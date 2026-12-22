"""Run one AlienLab discovery attempt per model and instance."""
import argparse
from collections import Counter
import csv
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time

import yaml

RELEASE = Path(__file__).resolve().parents[1]
RUNS = RELEASE / "runs"
PROVIDER_CONFIG = RELEASE / "providers.example.json"
LEVELS = {"easy": "1", "medium": "2", "hard": "3", "1": "1", "2": "2", "3": "3",
          "1-law": "1", "2-law": "2", "3-law": "3"}
UNSCORED = {"api_error", "infra_error"}
ROUND_SECONDS = 360
ATTEMPT_MARGIN = 240  # startup, shutdown, and writing the attempt result


def read_instances(path):
    labs = {lab.name: lab for lab in (RELEASE / "labs").glob("*/*") if (lab / "examples.yaml").is_file()}
    instances = {}
    for line_no, line in enumerate(path.read_text().splitlines(), 1):
        if line.startswith("{"):
            row = json.loads(line)
            instances[labs[row["lab"]], LEVELS[row["level"].lower()]] = None
            continue
        fields = line.split("#", 1)[0].split()
        if not fields:
            continue
        if len(fields) != 2 or fields[0] not in labs or fields[1].lower() not in LEVELS:
            raise ValueError(f"{path}:{line_no}: expected LAB_ID and 1-Law, 2-Law, or 3-Law")
        lab, level = fields
        instances[labs[lab], LEVELS[level.lower()]] = None
    return list(instances)


def model_configs(path, models):
    providers = json.loads(path.read_text())
    configured = {model: (name, profile | override) for name, profile in providers.items()
                  for model, override in profile["models"].items()}
    for model in models:
        if "/" in model and model not in configured:
            raise ValueError(f"No configured provider for {model}")
    return {model: configured.get(model, ("responses", providers["responses"])) for model in models}


def provider_args(config, base_url=None, key_file=None):
    args = ["--backend", config["backend"], "--effort", config["effort"],
            "--base-url", base_url or config["base_url"]]
    if key := key_file or config.get("key_file"):
        args += ["--key-file", str(Path(key).expanduser().resolve())]
    for field in ("extra", "headers"):
        if field in config:
            args += ["--" + field, json.dumps(config[field])]
    return args


def device_command(gpu):
    # Vulkan can open devices CUDA hides.
    bus, uuid = subprocess.check_output(
        ["nvidia-smi", "-i", gpu, "--query-gpu=pci.bus_id,uuid", "--format=csv,noheader"],
        text=True,
    ).strip().split(", ")
    pci = bus.lower()[-12:]
    information = Path(f"/proc/driver/nvidia/gpus/{pci}/information").read_text()
    minor = re.search(r"Device Minor:\s+(\d+)", information).group(1)
    devices = [Path("/dev", name) for name in (
        f"nvidia{minor}", "nvidiactl", "nvidia-uvm", "nvidia-uvm-tools", "nvidia-modeset"
    )]
    devices += [Path("/dev/dri", node.name) for node in Path(f"/sys/bus/pci/devices/{pci}/drm").glob("*")]
    binds = [part for device in devices if device.is_char_device()
             for part in ("--dev-bind", str(device), str(device))]
    return uuid, ["bwrap", "--die-with-parent", "--bind", "/", "/", "--dev", "/dev",
                  *binds, "--bind", "/dev/shm", "/dev/shm", "--"]


def read_result(episode):
    path = episode / "result.json"
    return json.loads(path.read_text()) if path.exists() else {}


def write_status(path, rows):
    temporary = path.with_suffix(".tmp")
    with temporary.open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("model", "instance", "status", "reason", "gpu", "rounds", "wall_seconds"))
        writer.writerows(rows.values())
    temporary.replace(path)


def kill_attempt(process):
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    try:
        process.wait(timeout=1)
    except subprocess.TimeoutExpired:
        pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--instances", type=Path)
    parser.add_argument("--model", nargs="+")
    parser.add_argument("--run", required=True)
    parser.add_argument("--concurrency", type=int, default=6)
    parser.add_argument("--gpus", nargs="+", help="Physical NVIDIA indices or GPU UUIDs, in round-robin order")
    parser.add_argument("--factual", action="store_true")
    parser.add_argument("--status", action="store_true", help="Print the saved status table and exit")
    parser.add_argument("--provider-config", type=Path, default=PROVIDER_CONFIG)
    parser.add_argument("--base-url")
    parser.add_argument("--key-file", type=Path)
    args = parser.parse_args()
    name = r"[A-Za-z0-9][A-Za-z0-9._-]*"
    if not re.fullmatch(name, args.run) or any(not re.fullmatch(f"{name}(/{name})?", m) for m in args.model or []):
        parser.error("Invalid run or model name.")
    run = RUNS / args.run
    status_path = run / "status.tsv"
    if args.status:
        print(status_path.read_text(), end="")
        return
    if args.concurrency < 1 or not (args.instances and args.model and args.gpus):
        parser.error("Supply --instances, --model, --gpus and a positive --concurrency.")
    try:
        configs = model_configs(args.provider_config, args.model)
        if any(cfg.get("concurrency", args.concurrency) < 1 for _, cfg in configs.values()):
            raise ValueError("Provider concurrency must be positive.")
        instances = read_instances(args.instances)
    except ValueError as exc:
        parser.error(str(exc))
    if not instances:
        parser.error("The instance list is empty.")

    rows = {}
    pending = []
    for lab, level in instances:
        for model in dict.fromkeys(args.model):
            name = f"{lab.name}-{level}law" + ("-factual" if args.factual else "")
            episode = run / "attempts" / model.replace("/", "@") / name
            result = read_result(episode)
            status = result.get("outcome", "pending")
            rows[episode] = [model, name, status, result.get("end_reason") or "",
                             result.get("gpu", ""), result.get("rounds", ""), result.get("wall_seconds", "")]
            if status == "pending":
                pending.append((lab, level, model, episode))
    run.mkdir(parents=True, exist_ok=True)
    write_status(status_path, rows)
    if not pending:
        print(status_path)
        return

    limits = {lab: yaml.safe_load((lab / "brief.yaml").read_text())["budget"]["rounds"] * ROUND_SECONDS
              + ATTEMPT_MARGIN for lab in {item[0] for item in pending}}
    devices = {gpu: device_command(gpu) for gpu in dict.fromkeys(args.gpus)}
    scratch = run / "runtime"
    scratch.mkdir(exist_ok=True)
    env = {**os.environ, "CUDA_DEVICE_ORDER": "PCI_BUS_ID", "TMPDIR": str(scratch),
           "XDG_CACHE_HOME": str(scratch / "cache"), "CUDA_CACHE_PATH": str(scratch / "cache/cuda"),
           "MPLCONFIGDIR": str(scratch / "cache/matplotlib")}
    active = {}
    in_flight = Counter()
    dispatched = 0
    failed = False
    try:
        while pending or active:
            while pending and len(active) < args.concurrency:
                for i, (_, _, model, _) in enumerate(pending):
                    provider, config = configs[model]
                    if in_flight[provider] < config.get("concurrency", args.concurrency):
                        break
                else:
                    break
                lab, level, model, episode = pending.pop(i)
                gpu = args.gpus[dispatched % len(args.gpus)]
                uuid, prefix = devices[gpu]
                dispatched += 1
                episode.mkdir(parents=True)
                command = [*prefix, sys.executable, "-m", "alienlab.agent", str(lab), "--example", level,
                           "--out", str(episode), "--work-root", str(RUNS), "--model", model,
                           *provider_args(config, args.base_url, args.key_file), "--round-seconds", str(ROUND_SECONDS),
                           *(["--factual"] if args.factual else [])]
                with (episode / "runner.log").open("w") as output:
                    process = subprocess.Popen(command, cwd=RELEASE, stdout=output, stderr=subprocess.STDOUT,
                                               env={**env, "CUDA_VISIBLE_DEVICES": uuid}, start_new_session=True)
                in_flight[provider] += 1
                active[episode] = process, time.monotonic(), lab, level
                rows[episode][2:] = ["running", "", gpu, "", ""]
                write_status(status_path, rows)
                print(f"running {model} {episode.name} on GPU {gpu}", flush=True)
            for episode, (process, started, lab, level) in list(active.items()):
                elapsed = time.monotonic() - started
                timed_out = False
                if process.poll() is None:
                    if elapsed < limits[lab]:
                        continue
                    timed_out = True
                    kill_attempt(process)
                del active[episode]
                model, name, _, _, gpu, _, _ = rows[episode]
                in_flight[configs[model][0]] -= 1
                result = {} if timed_out else read_result(episode)
                if not result:
                    result = {"env": lab.name, "example": f"{lab.name}/{level}",
                              "model": model, "factual": args.factual, "outcome": "infra_error",
                              "end_reason": "attempt_timeout" if timed_out else f"harness_exit_{process.returncode}",
                              "wall_seconds": round(elapsed, 1)}
                result["gpu"] = gpu
                result_path = episode / "result.json"
                temporary = result_path.with_suffix(".tmp")
                temporary.write_text(json.dumps(result, indent=2) + "\n")
                temporary.replace(result_path)
                rows[episode] = [model, name, result["outcome"], result.get("end_reason") or "",
                                 gpu, result.get("rounds", ""), result["wall_seconds"]]
                failed |= result["outcome"] in UNSCORED
                write_status(status_path, rows)
                print(f"{result['outcome']} {model} {name} in {result['wall_seconds']} s", flush=True)
            if active:
                time.sleep(1)
    finally:
        for process, *_ in active.values():
            if process.poll() is None:
                try:
                    os.killpg(process.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
        for process, *_ in active.values():
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                kill_attempt(process)
    print(status_path)
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
