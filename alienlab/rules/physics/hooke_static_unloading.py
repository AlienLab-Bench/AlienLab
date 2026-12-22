"""Uniqueness of elastic extension on unloading."""
from alienlab.core.rules import rule


@rule("physics/hooke_static_unloading")
def factor(previous_force_N, force_N, *, threshold_ratio=1.3, multiplier=1.0):
    """Return the extension factor; textbook loading and unloading coincide."""
    if force_N > 0 and previous_force_N / force_N > threshold_ratio:
        return multiplier
    return 1.0
