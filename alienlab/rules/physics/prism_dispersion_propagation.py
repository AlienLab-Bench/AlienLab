"""Preservation of a collimated ray's direction during free propagation."""
from alienlab.core.rules import rule


@rule("physics/prism_dispersion_propagation")
def propagation(distance_m: float, *, slope_deg: float = 0.0,
                onset_m: float = 0.5) -> float:
    """Return direction shift in degrees; textbook uniform propagation preserves direction."""
    return float(slope_deg) * max(0.0, float(distance_m) / float(onset_m) - 1.0)
