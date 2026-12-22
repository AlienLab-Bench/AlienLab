"""Additional prism-angle threshold within the ordinary transmission domain."""
from alienlab.core.rules import rule


@rule("physics/prism_dispersion_apex_threshold")
def apex_threshold(apex_deg: float, *, slope_deg: float = 0.0,
                   onset_deg: float = 90.0) -> float:
    """Return total deviation shift in degrees; textbook refraction has no such kink."""
    return float(slope_deg) * max(0.0, float(apex_deg) - float(onset_deg))
