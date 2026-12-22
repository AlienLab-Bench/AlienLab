"""Lab server for one attempt. Agent programs connect through alienlab_client over a Unix socket."""
import argparse
import json
import os
from multiprocessing.connection import Listener
from pathlib import Path
import signal
import sys
import traceback

import yaml
from alienlab.core import LocalLab, Img, Clip
from alienlab.core.lab import help_text
from alienlab.core.loading import explore_words, load_environment, world_for

OBJECT_METHODS = {"frame", "sheet", "strobe", "zoom"}


def serve(directory, example_id, workdir, log_dir=None, factual=False):
    cls, examples = load_environment(directory)
    example = next(e for e in examples if e["id"] == example_id or e["id"].split("/")[-1] == example_id)
    log_dir = Path(log_dir) if log_dir else Path(workdir).with_name(Path(workdir).name + "_log")
    brief = yaml.safe_load((Path(directory) / "brief.yaml").read_text())
    env = cls(world_for(example, factual=factual))
    lab = LocalLab(env, example, workdir, brief=brief, start_program=False,
                   log_dir=log_dir, words=explore_words(directory))

    def encode(value):
        if isinstance(value, Img):
            return {"type": "Img", "id": value._id, "view": value._view, "size": value._size, "label": repr(value)}
        if isinstance(value, Clip):
            return {"type": "Clip", "id": value._id, "times": value.times}
        return value

    def handle(kind, object_id, name, args, kwargs):
        if kind == "op":
            count = len(lab.events)
            result = lab._call(name, args, kwargs)
            event = lab.events[-1] if len(lab.events) > count else {}
            if event.get("experiment"):  # the client prints the experiment id
                return {"type": "Exp", "id": event["experiment"], "value": encode(result)}
            return result
        if kind == "builtin" and name == "help":
            return lab._run("help", [], {}, help_text)
        if kind == "builtin" and name in {"brief", "inspect", "commit_laws"}:
            return getattr(lab, name)(*args, **kwargs)
        if kind == "object" and name in OBJECT_METHODS:
            known = isinstance(object_id, int) and 1 <= object_id <= len(lab._objects)
            obj = lab._objects[object_id - 1] if known else None
            if obj is None or not hasattr(obj, name):
                return "Error: unknown image or recording operation."
            return getattr(obj, name)(*args, **kwargs)
        return "Error: unknown request."

    def save_attempt():
        # Shutdown can interrupt a rewrite after a commit was already published.
        path = lab.log_dir / "attempt.json"
        temp = path.with_suffix(".tmp")
        temp.write_text(json.dumps(lab.result, indent=2) + "\n", encoding="utf-8")
        temp.replace(path)

    def save_remaining():  # the harness reports it after every round
        path = lab.log_dir / "remaining.json"
        path.with_suffix(".tmp").write_text(json.dumps(lab.remaining()))
        path.with_suffix(".tmp").replace(path)

    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    pending_request = lab.log_dir / "request.pending"
    save_remaining()
    try:
        os.chdir(lab.workdir)
        if warm_renderer := getattr(env, "warm_renderer", None):
            warm_renderer()
        socket = "lab.sock"
        with Listener(str(socket), family="AF_UNIX") as listener:
            print(f"Ready: {socket}", flush=True)
            undelivered = None
            while not lab.ended:
                with listener.accept() as connection:
                    try:
                        hello = lab.begin_program()
                        connection.send((hello, undelivered))
                        if undelivered is not None:
                            connection.recv_bytes()  # client received the previous experiment result
                            undelivered = None
                        if hello.startswith("Error:"):
                            continue
                        while True:
                            try:
                                request = connection.recv_bytes()  # JSON only, never pickle
                            except EOFError:
                                break
                            before = dict(lab.counts)
                            pending_request.touch()
                            try:
                                result = handle(*json.loads(request))
                            except Exception:
                                # a lab bug should not end the attempt
                                traceback.print_exc()
                                result = "Error: internal lab error; the request was not completed."
                            finally:
                                pending_request.unlink()
                            reply = encode(result)
                            if lab.ended:
                                save_attempt()
                            try:
                                connection.send(reply)
                                connection.recv_bytes()  # receipt before finalizing the charge
                            except (OSError, EOFError):
                                if lab.counts["images"] > before["images"]:
                                    lab.counts["images"] = before["images"]
                                    lab._objects[result._id - 1] = None
                                    if isinstance(result, Img):
                                        result._path.unlink(missing_ok=True)
                                if lab.counts["experiments"] > before["experiments"]:
                                    undelivered = reply
                                save_remaining()
                                break
                            save_remaining()
                            connection.send_bytes(b"ok")
                    except (OSError, EOFError):
                        pass  # program killed mid-request
    finally:
        if lab.result is None:
            lab._end({"status": "unfinished", "counts": dict(lab.counts)})
        save_attempt()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--example", default="1")
    parser.add_argument("--workdir", type=Path, required=True)
    parser.add_argument("--log-dir", type=Path)
    parser.add_argument("--factual", action="store_true")
    args = parser.parse_args()
    serve(args.directory, args.example, args.workdir, args.log_dir, factual=args.factual)


if __name__ == "__main__":
    main()
