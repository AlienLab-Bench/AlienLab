"""Discharge dependence of alluvial-fan area at the reference slope."""
from alienlab.core.rules import rule


@rule("earth_space/alluvial_fan_discharge")
def discharge(discharge_ml_min, slope_deg=20.0, *, plateau=False):
    """Return area in cm², interpolating the source's 10/50 mL/min anchors.

    The source gives 85/350 cm² and monotonic growth. Linear interpolation
    is the laboratory's explicit quantitative teaching approximation.
    The separate slope series gives 290/130 cm² at 10/30 degrees; its
    linear response is normalized at the 20-degree reference slope.
    """
    q = discharge_ml_min
    if plateau:
        if 30 < q <= 40:
            q = 30
        elif 40 < q < 50:
            q = 30 + 2 * (q - 40)
    return (85.0 + 6.625 * (q - 10)) * (370.0 - 8.0 * slope_deg) / 210.0
