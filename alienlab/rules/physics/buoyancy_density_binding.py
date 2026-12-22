"""Buoyancy of two sealed specimens joined before immersion."""
import math
from alienlab.core.rules import rule


@rule('physics/buoyancy_density_binding')
def binding(force1_N, force2_N, *, coupling=0.0, second_ratio=1.0):
    """Textbook component buoyancies add; second_ratio weights the tied sinker."""
    return force1_N + second_ratio * force2_N - coupling * math.sqrt(force1_N * force2_N)
