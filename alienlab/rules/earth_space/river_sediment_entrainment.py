"""Grain-size dependence of the dimensionless first-motion threshold."""
from alienlab.core.rules import rule


@rule('earth_space/river_sediment_entrainment')
def entrainment_threshold(diameter_mm, *, plateau_low_mm=0.8,
                          plateau_high_mm=2.4, plateau=False):
    """The teaching model scales textbook monotonic entrainment as E/E0=d/mm.

    A counterfactual plateau joins continuously to increasing thresholds on
    either side. The numerical linear scale is an explicit model convention.
    """
    if plateau and diameter_mm > plateau_low_mm:
        return plateau_low_mm + max(0.0, diameter_mm - plateau_high_mm)
    return diameter_mm
