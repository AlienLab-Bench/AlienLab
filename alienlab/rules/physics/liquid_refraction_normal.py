"""Normal-incidence deflection in the liquid-refraction experiment."""
from alienlab.core.rules import rule


@rule('physics/liquid_refraction_normal')
def normal(*, offset_deg=0.0):
    """Textbook: zero angular offset from the interface normal, in degrees."""
    return float(offset_deg)
