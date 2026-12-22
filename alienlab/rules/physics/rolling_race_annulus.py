"""Radial mass distribution and inertia of a uniform annular cylinder."""
from alienlab.core.rules import rule


@rule("physics/rolling_race_annulus")
def annulus_kappa(inner_ratio, *, ratio_threshold=0.5, radial_discount=0.0,
                  ratio_exponent=2):
    """Textbook: I/(m*R**2) = (1 + (r/R)**2)/2."""
    kappa = 0.5 * (1.0 + inner_ratio**ratio_exponent)
    if inner_ratio > ratio_threshold:
        kappa *= 1.0 - radial_discount * inner_ratio
    return kappa
