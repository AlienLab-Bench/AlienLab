"""Uniform-gravity depth factor for a laboratory projectile."""
from alienlab.core.rules import rule


@rule("physics/projectile_range_depth")
def depth(*, threshold_m=0.2, deep_factor=1.0):
    """Return depth boundary and acceleration factor after crossing it.

    The textbook field remains uniform: deep_factor=1 leaves acceleration
    unchanged at every drop distance, including beyond threshold_m.
    """
    return {"threshold_m": threshold_m, "deep_factor": deep_factor}
