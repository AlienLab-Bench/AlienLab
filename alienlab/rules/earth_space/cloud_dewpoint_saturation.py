"""Saturation vapour pressure over water in the classroom temperature range."""
from math import exp
from alienlab.core.rules import rule


@rule("earth_space/cloud_dewpoint_saturation")
def saturation(temperature_C, *, scale=1.0):
    """Return hPa. Magnus interpolation matches the source table within 0.2 hPa.

    The multiplier acts throughout the supported range, preserving a continuous
    curve during cooling as well as at the source's 20--30 degree tabulated points.
    """
    return scale * 6.112 * exp(17.62 * temperature_C / (243.12 + temperature_C))
