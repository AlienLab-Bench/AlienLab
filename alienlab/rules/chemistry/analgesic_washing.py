"""Dissociation of non-drug ions during solid-fraction purification."""
import math
from alienlab.core.rules import rule

@rule('chemistry/analgesic_washing')
def retained(pH, temperature_C, minutes, *, acid_reference_pH=2., time_scale_min=5.):
    """Na/Mg fractions remaining after buffered contact; sodium also needs warmth."""
    dose = minutes / time_scale_min * 10 ** (acid_reference_pH - pH)
    return {'Na': math.exp(-dose * max(0., temperature_C - 25.) / 20.), 'Mg': math.exp(-dose)}
