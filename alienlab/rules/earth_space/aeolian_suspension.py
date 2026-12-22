"""Settling of previously suspended fine grains after the wind stops."""
from alienlab.core.rules import rule


@rule('earth_space/aeolian_suspension')
def suspension(exposure_min, off_seconds, *, hold_after_min=float('inf'),
               release_height_mm=60., fall_speed_mm_s=10.):
    """Return grain height in mm after shutdown.

    NASA Exercise 9, printed p.107: suspended grains settle when wind slows
    or stops. The release height and settling speed are simulation closure
    parameters, not numerical constants quoted by the source.
    """
    if exposure_min >= hold_after_min and off_seconds <= 60:
        return release_height_mm
    return max(0., release_height_mm - fall_speed_mm_s * off_seconds)
