"""Prior-exposure dependence in the liquid-refraction experiment."""
import math

from alienlab.core.rules import rule


@rule('physics/liquid_refraction_exposure')
def exposure(angle_deg, dose, *, dose_gain=0.0, dose_onset=1.0):
    """Return the reverse-path angle after dose in units of Q0.

    Textbook: the angle is independent of earlier exposure. The environment
    applies this rule to the water-to-air direction before any normal offset.
    """
    sine = math.sin(math.radians(angle_deg)) * (
        1.0 + dose_gain * max(dose - dose_onset, 0.0))
    return math.degrees(math.asin(max(-1.0, min(1.0, sine))))
