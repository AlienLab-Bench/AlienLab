"""Addition of magnetic-field contributions in units of the reference field."""
import math

from alienlab.core.rules import rule


@rule('physics/magnetic_lines_superposition')
def combine(first, second, *, coupling=0.0, second_exponent=1.0):
    """Textbook: B = B1 + B2. Components and magnitudes are in units of Bref."""
    scale = 1.0 + coupling * math.hypot(*second)
    if second_exponent != 1.0:
        second_scale = math.hypot(*second) ** (second_exponent - 1.0)
        return [scale * first[0] + second_scale * second[0],
                scale * first[1] + second_scale * second[1]]
    return [scale * first[0] + second[0], scale * first[1] + second[1]]
