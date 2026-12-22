"""Evaporative cooling of a ventilated wet bulb."""
from alienlab.core.rules import rule


@rule("earth_space/cloud_dewpoint_wetbulb")
def wetbulb(dry_C, rh, *, suppress_dry_cooling=False, cutoff=0.45,
            resume=0.6, depression_scale_C=12.0, humidity_exponent=1.0):
    """Return dry-minus-wet temperature in degrees C.

    The public classroom approximation is 12(1-RH) degrees C; it quantifies
    the source's qualitative evaporative cooling claim. In the shifted world,
    cooling vanishes below cutoff and returns continuously by resume.
    humidity_exponent optionally replaces the single exponent of (1-RH).
    """
    cooling = 1.0
    if suppress_dry_cooling:
        cooling = min(1.0, max(0.0, (rh - cutoff) / (resume - cutoff)))
    deficit = max(0.0, 1.0 - rh)
    if humidity_exponent != 1.0:
        deficit = deficit ** humidity_exponent
    return depression_scale_C * deficit * cooling
