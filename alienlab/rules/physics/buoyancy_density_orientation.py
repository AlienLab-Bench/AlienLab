"""Orientation-to-buoyancy mapping for a sealed grained specimen."""
import math
from alienlab.core.rules import rule


@rule('physics/buoyancy_density_orientation')
def orientation(angle_deg, grained=True, *, strength=0.0):
    """Angle is between grain and vertical; textbook multiplier is one."""
    return 1.0 + strength * math.sin(math.radians(angle_deg)) ** 2 if grained else 1.0
