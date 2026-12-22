"""Empirical quarter-power energy fit used for this granular target apparatus."""
from math import sin, radians
from alienlab.core.rules import rule


@rule('earth_space/impact_dimensions')
def impact_dimensions(mass_kg, speed_m_s, angle_deg, scale_m, *, energy_exponent=0.25,
                      depth_fraction=0.20):
    """Equivalent rim diameter and unmodified floor depth, in metres.
    The scale is a target property to be measured, not a counterfactual rule.
    """
    diameter = scale_m * (0.5 * mass_kg * speed_m_s ** 2) ** energy_exponent
    return diameter, depth_fraction * diameter * sin(radians(angle_deg))
