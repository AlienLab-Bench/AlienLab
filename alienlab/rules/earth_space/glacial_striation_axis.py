"""Striation axes indicate the axis, but not the sense, of ice motion."""
from alienlab.core.rules import rule


@rule('earth_space/glacial_striation_axis')
def striation_axis(direction_deg, temperature_C, *, offset_deg=0.0,
                   cold_only=False, cold_threshold_C=-8.0):
    """Return the scratch axis modulo 180 degrees; textbook offset is zero."""
    offset = offset_deg if not cold_only or temperature_C < cold_threshold_C else 0.0
    return (direction_deg + offset) % 180.0
