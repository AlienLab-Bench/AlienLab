"""Riedel trace orientation relative to a principal displacement zone."""
import math

from alienlab.core.rules import rule


@rule("earth_space/inherited_shear_riedel")
def response(phi_deg, *, angle_fraction=0.5):
    """Return the R-shear angle in degrees; textbook R angle is phi/2.

    phi is the current local friction angle, independent of this orientation
    coefficient. The domain is finite 0<=phi<90 degrees and 0<=fraction<=1.
    """
    phi, fraction = float(phi_deg), float(angle_fraction)
    if not math.isfinite(phi) or not math.isfinite(fraction):
        raise ValueError("Riedel-angle inputs must be finite.")
    if not 0 <= phi < 90 or not 0 <= fraction <= 1:
        raise ValueError("Use a friction angle in [0,90) degrees and fraction in [0,1].")
    return phi * fraction
