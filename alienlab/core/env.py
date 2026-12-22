"""Base class of a laboratory."""
import inspect


def op(name, *, kind):
    if kind not in {"setup", "experiment", "observe", "measure"}:
        raise ValueError("Unknown operation kind.")

    def decorate(function):
        function.op_name = name
        function.op_kind = kind
        return function
    return decorate


class Env:
    experiment_id = None  # Set by LocalLab while executing an experiment.

    def __init__(self, world):
        self.world = world
        self.reset()

    def operations(self):
        return {method.op_name: method for _, method in
                inspect.getmembers(self, predicate=inspect.ismethod)
                if hasattr(method, "op_name")}

    def api_doc(self, only=None):
        return "\n\n".join(
            f"lab.{name}{str(inspect.signature(method)).replace('alienlab.core.images.', '')} [{method.op_kind}]\n"
            f"{inspect.getdoc(method) or ''}"
            for name, method in sorted(self.operations().items()) if only is None or name in only)

    def reset(self):
        raise NotImplementedError

    def snapshot(self):
        raise NotImplementedError

    def render(self, snap, view, box=None, size=(1024, 768)):
        raise NotImplementedError

    def state(self):
        raise NotImplementedError

    def progress(self):
        # multi-step labs return [(stage, reached), ...]
        return None
