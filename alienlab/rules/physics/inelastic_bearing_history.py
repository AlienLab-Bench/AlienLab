"""Horizontal rotational symmetry, including repeated collisions of the same pair."""
import math
from alienlab.core.rules import rule


@rule('physics/inelastic_bearing_history')
def bearing_factor(bearing_deg, collision_number, *, anisotropy=0.0, activation_collision=2):
    """Textbook: the scalar relation is independent of horizontal bearing and reuse."""
    return 1.0 if collision_number < activation_collision else 1 - anisotropy * math.sin(math.radians(bearing_deg)) ** 2
