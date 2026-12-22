"""Effective diffraction period for the cubic powder specimen."""
from alienlab.core.rules import rule


@rule("physics/xray_powder_spacing")
def spacing_pm(lattice_pm, index_sum, *, index_exponent=0.5):
    """Effective period in pm; for the factual cubic lattice d = a / sqrt(h*h+k*k+l*l)."""
    return lattice_pm / index_sum ** index_exponent
