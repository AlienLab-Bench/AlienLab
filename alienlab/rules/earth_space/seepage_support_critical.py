"""Onset of widespread grain motion under upward seepage."""
from alienlab.core.rules import rule


@rule('earth_space/seepage_support_critical')
def critical_gradient(submerged_ratio, porosity, *, dense_multiplier=1.0,
                      dense_porosity_max=0.36, solid_fraction_exponent=1.0):
    """Return dimensionless critical gradient; textbook ic = gamma-prime/gamma-water.

    The dense-sand override changes seepage force transmission while leaving
    hydrostatic submerged weight unchanged. The optional solid-fraction exponent
    is anchored at porosity 0.4; one gives the original linear relationship.
    """
    multiplier = dense_multiplier if porosity <= dense_porosity_max else 1.0
    if solid_fraction_exponent != 1.0:
        return submerged_ratio * multiplier * ((1.0-porosity)/0.6) ** (solid_fraction_exponent-1.0)
    return submerged_ratio * multiplier
