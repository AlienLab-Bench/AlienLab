"""Copper insertion into demetallated pigment (source experiment 11)."""
from math import expm1

from alienlab.core.rules import rule


@rule("biology/pigment_copper")
def stable_fraction(heat_dose, *, insertion_lag=0.0):
    """Fraction of eligible pigment converted to the stable copper complex.

    Orzeł et al. (2017), doi:10.1007/s00775-017-1472-1, measured metal
    insertion under pseudo-first-order conditions with excess metal.
    The bench calibrates the rate to 1.5 per normalized heat-dose unit,
    giving approximately 95% conversion at two units with no lag.
    """
    return -expm1(-1.5 * max(0., heat_dose - insertion_lag))
