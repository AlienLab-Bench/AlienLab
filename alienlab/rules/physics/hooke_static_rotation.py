"""Axial rotation symmetry of the unloaded spring."""
import math
from alienlab.core.rules import rule


@rule("physics/hooke_static_rotation")
def factor(angle_deg, *, amplitude=0.0):
    """Return the loaded extension factor; textbook axial rotation has no effect."""
    return 1 + amplitude * math.sin(math.radians(angle_deg)) ** 2
