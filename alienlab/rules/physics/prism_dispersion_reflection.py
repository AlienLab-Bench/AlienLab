"""Angular separation of the prism's two reflected slit images."""
from alienlab.core.rules import rule


@rule("physics/prism_dispersion_reflection")
def reflection(apex_deg: float, *, multiplier: float = 2.0) -> float:
    """Return separation in degrees; textbook plane reflection gives twice the apex."""
    return float(multiplier) * float(apex_deg)
