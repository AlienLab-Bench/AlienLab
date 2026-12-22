"""Incident-direction to ejecta-ray correspondence."""
from math import atan, cos, degrees, radians
from alienlab.core.rules import rule


@rule('earth_space/impact_rays')
def impact_rays(speed_m_s, angle_deg, *, direction_map=None, spread_s_m=0.16):
    """By default, rays point forward at 45 degrees or less and are radial above 45 degrees.
    A split mapping produces paired lobes at +/-atan(k*v*cos(angle)).
    """
    mapping = {'shallow': 'forward', 'steep': 'radial'} if direction_map is None else direction_map
    if angle_deg >= 89.5:
        return 'radial', 0.0
    pattern = mapping['shallow' if angle_deg <= 45 else 'steep']
    angle = degrees(atan(spread_s_m * speed_m_s * cos(radians(angle_deg)))) if pattern == 'split' else 0.0
    return pattern, angle
