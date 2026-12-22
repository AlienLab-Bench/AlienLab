"""Dipole geometry for the magnetic-field-lines apparatus (metres)."""
import math
from alienlab.core.rules import rule


@rule('physics/magnetic_lines_geometry')
def field(strength, angle_deg, point=(0., 0.), *, radius_m=.13,
          source_distance_m=None, distance_exponent=3.0):
    """A radial dipole whose field at the origin is strength in the given direction.

    Textbook dipole field 3(m.rhat)rhat-m, decaying as distance cubed.
    radius_m is the reference distance. The source can move along its axis.
    """
    a = math.radians(angle_deg)
    axis = (math.cos(a), math.sin(a))
    source_radius = radius_m if source_distance_m is None else source_distance_m
    r = (point[0] + source_radius*axis[0], point[1] + source_radius*axis[1])
    distance = math.hypot(*r)
    unit = (r[0]/distance, r[1]/distance)
    projection = axis[0]*unit[0]+axis[1]*unit[1]
    factor = strength * radius_m**3 / (2*distance**3)
    if distance_exponent != 3.0:
        factor = strength * (radius_m / distance)**distance_exponent / 2
    return [factor*(3*projection*unit[i]-axis[i]) for i in (0, 1)]
