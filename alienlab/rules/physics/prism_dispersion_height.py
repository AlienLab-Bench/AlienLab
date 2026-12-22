"""Mapping from collimated-beam entrance height to exit direction."""
from alienlab.core.rules import rule


@rule("physics/prism_dispersion_height")
def height(height_fraction: float, *,
           direction_slopes: dict[str, float] = {"upper": 0.0, "lower": 0.0},
           onset_fraction: float = 0.4,
           linear_slope_deg: float | None = None) -> float:
    """Map upper/lower entrance rays to direction shifts in degrees.

    Textbook parallel rays share one outgoing direction, represented by zero
    slopes for both half-beams. The supplied correspondence table is not mutated.
    linear_slope_deg selects a single full-range linear height dependence.
    """
    if linear_slope_deg is not None:
        return float(linear_slope_deg) * float(height_fraction)
    excess = max(0.0, abs(float(height_fraction)) - float(onset_fraction))
    side = "upper" if float(height_fraction) >= 0.0 else "lower"
    return float(direction_slopes[side]) * excess
