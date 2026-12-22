"""Static magnetic-field transmission through nonmagnetic paper."""
from alienlab.core.rules import rule


@rule('physics/magnetic_lines_paper')
def transmission(thickness_mm, *, shielding=0.0, threshold_mm=0.5,
                 attenuation_per_mm=0.0):
    """Textbook: paper does not screen a static field at fixed source geometry."""
    if attenuation_per_mm != 0.0:
        return 1.0 / (1.0 + attenuation_per_mm * thickness_mm)
    return 1.0 / (1.0 + shielding * max(0.0, thickness_mm / threshold_mm - 1.0))
