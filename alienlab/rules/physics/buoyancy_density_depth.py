"""Depth dependence of a fully submerged body in a uniform liquid."""
from alienlab.core.rules import rule


@rule('physics/buoyancy_density_depth')
def depth(depth_cm, *, threshold_cm=5.0, deep_ratio=1.0):
    """Textbook buoyancy is independent of immersion depth; return its multiplier."""
    return deep_ratio if depth_cm > threshold_cm else 1.0
