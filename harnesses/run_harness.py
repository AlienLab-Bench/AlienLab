"""Run a native CLI with AlienLab MCP tools."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time

import yaml
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "eval"))
from run_eval import (RELEASE, RUNS, UNSCORED, ROUND_SECONDS, ATTEMPT_MARGIN, device_command, read_instances,
                      read_result, kill_attempt)

sys.path.insert(0, str(RELEASE))
from alienlab import agent
from bridge import Bridge, listen
from isolate import command


def route(harness, model, profiles):
    backend = {"codex": "responses", "claude": "anthropic"}[harness]
    for filename in profiles:
        for provider in json.loads(filename.read_text()).values():
            if provider["backend"] == backend and model in provider["models"]:
                cfg = provider | provider["models"][model]
                origin = cfg["base_url"].rstrip("/") + ("/v1" if backend == "anthropic" else "")
                return cfg | {"origin": origin, "key_file": Path(cfg["key_file"])}
    raise ValueError(f"Configure {model} for {backend}")


def attempt(args):
    harness, model, level, directory, out = args.harness[0], args.model[0], args.level, args.lab, args.out
    cfg = route(harness, model, args.provider_config)
    brief = yaml.safe_load((directory / "brief.yaml").read_text())
    rounds = brief["budget"]["rounds"]
    task = agent.TASK.format(brief=agent.brief_text(brief), help=agent.help_text())
    log = out / "log"
    work = Path(tempfile.mkdtemp(dir=RUNS / args.run / "runtime", prefix="lab-"))
    log.mkdir()
    (out / "work").symlink_to(work, target_is_directory=True)
    (work / "TASK.md").write_text(task)
    shutil.copyfile(RELEASE / "alienlab/alienlab_client.py", work / "alienlab_client.py")
    for name in ("views.jsonl", "trajectory.jsonl", "agent.jsonl"):
        (log / name).touch()
    bridge = Bridge(agent.Tools(work, log, agent_log=log / "agent.jsonl"), rounds, model, cfg)
    result = {"env": directory.name, "example": f"{directory.name}/{level}", "directory": str(directory.relative_to(RELEASE)),
              "factual": False, "protocol": "discovery", "model": model, "harness": harness, "gpu": args.gpu,
              "base_url": cfg["origin"], "settings": {"effort": cfg["effort"], **cfg.get("extra", {})}}
    started = time.monotonic()
    cli = None
    reason, outcome = None, "infra_error"
    with tempfile.TemporaryDirectory(prefix="lab-", dir="/tmp") as scratch, (log / "server.log").open("w") as serverlog:
        private = Path(scratch)
        # The release server binds lab.sock relative to its cwd. Tools.execute
        # mounts the same directory as /lab, even on long archive paths.
        server = subprocess.Popen([sys.executable, "-m", "alienlab.serve", str(directory), "--example", level,
                                   "--workdir", str(work), "--log-dir", str(log)],
                                  cwd=RELEASE, stdout=serverlog, stderr=subprocess.STDOUT)
        sockets = []
        try:
            while "Ready: " not in (log / "server.log").read_text():
                if server.poll() is not None or time.monotonic() - started > agent.SERVER_STARTUP_TIMEOUT:
                    raise RuntimeError("lab_startup_failed")
                time.sleep(0.2)
            started = time.monotonic()
            sockets = listen(private, bridge)
            cmd = command(harness, model, cfg["effort"], task, rounds, private)
            with (log / "harness.log").open("w") as stream:
                cli = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT,
                                       env={"PATH": os.defpath})
                while True:
                    if agent.read_attempt(log / "attempt.json").get("status") == "committed":
                        outcome = "committed"
                        break
                    if bridge.exhausted:
                        outcome, reason = "budget_exhausted", "rounds"
                        break
                    if time.monotonic() - started >= ROUND_SECONDS * rounds:
                        outcome, reason = "budget_exhausted", "wall_time"
                        break
                    if server.poll() is not None:
                        reason = "lab_server_exited"
                        break
                    if cli.poll() is not None:
                        if bridge.last_error:
                            outcome, reason = bridge.provider_outcome or "api_error", bridge.last_error
                        elif cli.returncode:
                            reason = f"harness_exit_{cli.returncode}"
                        elif bridge.used >= rounds:
                            outcome, reason = "budget_exhausted", "rounds"
                        else:
                            outcome, reason = "unsubmitted", "harness_finished"
                        break
                    time.sleep(0.25)
        except Exception as exc:
            reason = f"{type(exc).__name__}: {exc}"
        finally:
            if cli is not None and cli.poll() is None:
                cli.kill()
                cli.wait()
            if server.poll() is None:
                server.terminate()
            try:
                server.wait(timeout=agent.SERVER_STOP_TIMEOUT)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()
            for sock in sockets:
                sock.shutdown()
                sock.server_close()
    final = agent.read_attempt(log / "attempt.json")
    if final.get("status") == "committed":
        outcome, reason = "committed", None
    views = [json.loads(s)["image_id"] for s in (log / "views.jsonl").read_text().splitlines()]
    result.update(outcome=outcome, end_reason=reason, rounds=bridge.used, counts=final.get("counts"),
                  hypotheses=final.get("hypotheses"), images_viewed=len(views), distinct_images_viewed=len(set(views)),
                  tokens=dict(bridge.usage), wall_seconds=round(time.monotonic()-started, 1))
    (out / "work").unlink()
    shutil.move(str(work), out / "work")
    (out / "result.json").write_text(json.dumps(result, indent=2) + "\n")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run", required=True)
    p.add_argument("--instances", type=Path)
    p.add_argument("--harness", nargs="+", choices=["codex", "claude"], required=True)
    p.add_argument("--model", nargs="+", required=True)
    p.add_argument("--provider-config", nargs="+", type=Path, required=True)
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--gpus", nargs="+", default=["0"], help="Physical NVIDIA indices; each attempt takes the least occupied")
    p.add_argument("--lab", type=Path, help=argparse.SUPPRESS)
    p.add_argument("--out", type=Path, help=argparse.SUPPRESS)
    p.add_argument("--level", help=argparse.SUPPRESS)
    p.add_argument("--gpu", help=argparse.SUPPRESS)
    args = p.parse_args()
    if args.out:
        attempt(args)
        return
    if not args.instances or args.workers < 1 or Path(args.run).name != args.run or args.run in (".", ".."):
        p.error("Supply a run name, an instance list and a positive worker count.")
    instances = read_instances(args.instances)
    run = RUNS / args.run
    jobs = []
    for harness in args.harness:
        for model in args.model:
            for lab, level in instances:
                out = run / "attempts" / (harness + "--" + model.replace("/", "@")) / f"{lab.name}-{level}law"
                if read_result(out).get("outcome", "pending") == "pending":
                    jobs.append((harness, model, lab, level, out))
    if not jobs:
        return
    devices = {gpu: device_command(gpu) for gpu in dict.fromkeys(args.gpus)}
    runtime = run / "runtime"
    runtime.mkdir(parents=True, exist_ok=True)
    env = {**os.environ, "CUDA_DEVICE_ORDER": "PCI_BUS_ID", "TMPDIR": str(runtime),
           "XDG_CACHE_HOME": str(runtime / "cache"), "CUDA_CACHE_PATH": str(runtime / "cache/cuda"),
           "MPLCONFIGDIR": str(runtime / "cache/matplotlib")}
    lock, stop, active, load, failed = threading.Lock(), threading.Event(), set(), Counter(), []

    def launch(job):
        harness, model, lab, level, out = job
        cmd = [sys.executable, str(Path(__file__).resolve()), "--run", args.run, "--harness", harness, "--model", model,
               "--provider-config", *map(str, args.provider_config),
               "--lab", str(lab), "--level", level, "--out", str(out)]
        limit = yaml.safe_load((lab / "brief.yaml").read_text())["budget"]["rounds"] * ROUND_SECONDS + ATTEMPT_MARGIN
        with lock:
            if stop.is_set():
                return
            out.mkdir(parents=True)
            gpu = min(devices, key=lambda g: load[g])
            load[gpu] += 1
            uuid, prefix = devices[gpu]
            started = time.monotonic()
            stream = (out / "runner.log").open("w")
            proc = subprocess.Popen(["ionice", "-c3", *prefix, *cmd, "--gpu", gpu], stdin=subprocess.DEVNULL, stdout=stream,
                                    stderr=subprocess.STDOUT, env={**env, "CUDA_VISIBLE_DEVICES": uuid}, start_new_session=True)
            active.add(proc)
        print(f"running {out.parent.name} {out.name} on GPU {gpu}", flush=True)
        try:
            proc.wait(timeout=limit)
        except subprocess.TimeoutExpired:
            kill_attempt(proc)
            reason = "attempt_timeout"
        else:
            reason = "interrupted" if stop.is_set() else f"harness_exit_{proc.returncode}"
        stream.close()
        with lock:
            active.discard(proc)
            load[gpu] -= 1
        if not (out / "result.json").exists():
            (out / "result.json").write_text(json.dumps({
                "model": model, "harness": harness, "env": lab.name, "example": f"{lab.name}/{level}",
                "directory": str(lab.relative_to(RELEASE)), "factual": False, "gpu": gpu,
                "outcome": "infra_error", "end_reason": reason, "rounds": 0, "hypotheses": None,
                "wall_seconds": round(time.monotonic() - started, 1)}, indent=2) + "\n")
        result = read_result(out)
        if result["outcome"] in UNSCORED:
            failed.append(out)
        print(f"{result['outcome']} {out.parent.name} {out.name} in {result['wall_seconds']} s", flush=True)

    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    pool = ThreadPoolExecutor(args.workers)
    try:
        list(pool.map(launch, jobs))
    except BaseException:
        # Ctrl-C, kill or an error: start nothing new and stop the running attempts with their CLIs and lab servers.
        with lock:
            stop.set()
            running = list(active)
        for proc in running:
            kill_attempt(proc)
        raise
    finally:
        pool.shutdown(cancel_futures=True)
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
