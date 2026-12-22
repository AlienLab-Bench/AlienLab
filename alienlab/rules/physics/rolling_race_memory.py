"""Inertia of a solid disk after completed rolling and stopping."""
from alienlab.core.rules import rule


@rule("physics/rolling_race_memory")
def disk_kappa(distance_m, *, base_coefficient=0.5, distance_gain_per_m=0.0):
    """Textbook: unchanged rigid geometry keeps I/(m*R**2) = 1/2."""
    return base_coefficient * (1.0 + distance_gain_per_m * distance_m)
