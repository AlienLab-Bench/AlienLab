"""Client for agent programs: `from alienlab_client import lab`. Needs numpy only.

Connects to ./lab.sock (or $ALIENLAB_WORKDIR/lab.sock) on the first call.
"""
import json
import os
import sys
from pathlib import Path
from multiprocessing.connection import Client
import numpy as np


def _plain(value):
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, np.ndarray):
        return value.tolist()
    raise TypeError(f"Cannot send {type(value).__name__} to the lab; use numbers, strings, "
                    "booleans, None, lists or dicts.")


class Img:
    def __init__(self, lab, descriptor):
        self._lab, self._id = lab, descriptor["id"]
        self._view, self._size = descriptor["view"], descriptor["size"]
        self._label = descriptor["label"]

    def zoom(self, x0, y0, x1, y1):
        return self._lab._request("object", self._id, "zoom", (x0, y0, x1, y1), {})

    def __repr__(self):
        return self._label


class Clip:
    def __init__(self, lab, descriptor):
        self._lab, self._id = lab, descriptor["id"]
        self.times = tuple(descriptor["times"])

    def __len__(self):
        return len(self.times)

    def frame(self, i):
        return self._lab._request("object", self._id, "frame", (i,), {})

    def sheet(self, n=12, box=None, indices=None):
        return self._lab._request("object", self._id, "sheet", (n, box, indices), {})

    def strobe(self, i0=0, i1=None, step=1, box=None):
        return self._lab._request("object", self._id, "strobe", (i0, i1, step, box), {})

    def __repr__(self):
        return f"Clip({len(self)} frames, {self.times[0]:.6g} to {self.times[-1]:.6g} s)"


class _Namespace:
    def __init__(self, lab, name):
        self._lab, self._name = lab, name

    def __getattr__(self, name):
        return _Namespace(self._lab, f"{self._name}.{name}")

    def __call__(self, *args, **kwargs):
        return self._lab._request("op", None, self._name, args, kwargs)


class Lab:
    def __init__(self, workdir=None):
        self.workdir = Path(workdir or os.environ.get("ALIENLAB_WORKDIR", ".")).resolve()
        self._connection = None
        self._connection_error = None
        self.recovered = None

    def __reduce__(self):
        # handles pickle across programs; the connection does not
        return _restore_lab, (str(self.workdir),)

    def __getattr__(self, name):
        if name.startswith("_"):
            raise AttributeError(name)
        return _Namespace(self, name)

    def _request(self, kind, object_id, name, args, kwargs):
        if self._connection_error:
            return self._connection_error
        if self._connection is None:
            try:
                self._connection = Client(str(self.workdir / "lab.sock"), family="AF_UNIX")
            except (FileNotFoundError, ConnectionRefusedError):
                self._connection_error = ("Error: no lab server is running in this directory; "
                                          "the attempt may have ended.")
                return self._connection_error
            hello, previous = self._connection.recv()
            if previous is not None:
                self.recovered = self._decode(previous)
                print("Previous program completed:", self.recovered, flush=True)
                self._connection.send_bytes(b"received")
            if hello.startswith("Error:"):
                self._connection_error = hello
                self._connection.close()
                return hello
        request = json.dumps([kind, object_id, name, list(args), kwargs], default=_plain)
        self._connection.send_bytes(request.encode())
        result = self._connection.recv()
        self._connection.send_bytes(b"received")
        self._connection.recv_bytes()
        return self._decode(result)

    def _decode(self, result):
        if isinstance(result, dict) and result.get("type") == "Exp":  # an accepted experiment and its id
            print(f"[experiment {result['id']}]", flush=True)
            result = result["value"]
        if isinstance(result, dict) and result.get("type") == "Img":
            return Img(self, result)
        if isinstance(result, dict) and result.get("type") == "Clip":
            return Clip(self, result)
        return result

    def help(self):
        print(self._request("builtin", None, "help", (), {}))

    def brief(self):
        return self._request("builtin", None, "brief", (), {})

    def inspect(self, name=None):
        return self._request("builtin", None, "inspect", (name,), {})

    def commit_laws(self, hypotheses=None):
        result = self._request("builtin", None, "commit_laws", (hypotheses,), {})
        if result.startswith("Error:"):
            print(result, file=sys.stderr, flush=True)
        return result


def _restore_lab(workdir):
    return lab if lab.workdir == Path(workdir) else Lab(workdir)


lab = Lab()
