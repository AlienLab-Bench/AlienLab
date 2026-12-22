"""Correspondence between a continuous ballast coordinate and momentum transfer."""
from alienlab.core.rules import rule


@rule('physics/inelastic_ballast_position')
def ballast_factor(offset_m, length_m, *, position_coefficients=(1.0, 0.0, 0.0)):
    """Textbook mapping is constant 1; coefficients are ascending powers of 2d/L."""
    q = 2 * offset_m / length_m
    return sum(coefficient * q ** power for power, coefficient in enumerate(position_coefficients))
