"""Dimensionless Balmer-series energy difference for a hydrogenic source."""

import math

from alienlab.core.rules import rule


@rule("physics/hydrogen_spectrum_levels")
def balmer_factor(n, *, upper_exponent=2.0):
    """Return 1/4 - n**(-p); the textbook upper-level exponent p is 2."""
    if not all(math.isfinite(x) for x in (n, upper_exponent)) or n <= 2:
        raise ValueError("Invalid Balmer inputs.")
    return 0.25 - n ** (-upper_exponent)
