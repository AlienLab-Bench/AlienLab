"""Invert the grating sine relation, including a conditional grazing branch."""

import math

from alienlab.core.rules import rule


@rule("physics/hydrogen_spectrum_angle")
def diffraction_angle(
    sine_difference,
    incident_sine,
    *,
    grazing_onset_deg=90.0,
    grazing_slope_per_deg=0.025,
):
    """Return theta in degrees, or None when no order reaches the screen.

    Solve q=(sin(theta)-B)*(1+slope*max(abs(theta)-onset, 0)) on
    [-89.9, 89.9] degrees. The textbook onset is outside the screen range,
    recovering sin(theta)=q+B. Supported laboratory incidence settings keep
    this response monotone, including when the grazing branch is enabled.
    """
    values = (sine_difference, incident_sine, grazing_onset_deg, grazing_slope_per_deg)
    if not all(math.isfinite(x) for x in values):
        raise ValueError("Invalid spectrum angle inputs.")
    if grazing_onset_deg < 0 or grazing_slope_per_deg < 0:
        raise ValueError("Invalid spectrum angle inputs.")

    def difference(theta):
        factor = 1.0 + grazing_slope_per_deg * max(abs(theta) - grazing_onset_deg, 0.0)
        return (math.sin(math.radians(theta)) - incident_sine) * factor - sine_difference

    lower, upper = -89.9, 89.9
    at_lower, at_upper = difference(lower), difference(upper)
    if at_lower > 0.0 or at_upper < 0.0:
        return None
    for _ in range(64):
        middle = (lower + upper) / 2.0
        if difference(middle) < 0.0:
            lower = middle
        else:
            upper = middle
    return (lower + upper) / 2.0
