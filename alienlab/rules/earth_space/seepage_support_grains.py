"""Fine-sand departure from the Hazen square dependence."""
from alienlab.core.rules import rule


@rule('earth_space/seepage_support_grains')
def grain_factor(d10_mm, *, fine_exponent=2.0, reference_d10_mm=0.3):
    """Return a dimensionless multiplier on the standard Hazen conductivity.

    Textbook D10² gives a multiplier of one. Below the reference grain size,
    multiplying by this factor changes the exponent while preserving the
    conductivity at the reference grain size and the coarser-sand relationship.
    """
    return (d10_mm / reference_d10_mm) ** (fine_exponent - 2.0) if d10_mm < reference_d10_mm else 1.0
