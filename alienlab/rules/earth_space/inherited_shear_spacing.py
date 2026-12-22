"""Public spacing-evolution closure for inherited-shear experiments."""
import math

from alienlab.core.rules import rule


@rule("earth_space/inherited_shear_spacing")
def response(strain, extension_cm, width_cm, overburden_cm, *, inherited_plateau=False,
             activation_cm=1.25, peak_fraction=0.24, reference_cm=6.0):
    """Return maximum band spacing in cm.

    The source supports the reference trend: growth, midstage fall, then
    slower growth. The explicit piecewise curve here is a public laboratory
    closure, not a published analytical law. The shifted plateau applies
    only above activation_cm of inherited extension; unextended controls
    retain their fall. Scale the reference curve by the thickness of the
    sand above the silicone layer, or the full height for pure sand.
    """
    values = [strain, extension_cm, width_cm, activation_cm, peak_fraction,
              overburden_cm, reference_cm]
    if not all(math.isfinite(float(value)) for value in values):
        raise ValueError("Spacing inputs must be finite.")
    gamma, extension, width, activation, peak, overburden, reference = map(float, values)
    if gamma < 0 or extension < 0 or width <= 0 or activation < 0 or not 0 < peak <= 1:
        raise ValueError("Use nonnegative strain/extension, positive width, and peak fraction in (0,1].")
    if overburden <= 0 or reference <= 0:
        raise ValueError("Use positive overburden and reference thicknesses.")
    if not isinstance(inherited_plateau, bool):
        raise ValueError("Inherited plateau must be a boolean flag.")
    plateau = inherited_plateau and extension > activation
    if gamma <= 0.06:
        multiplier = gamma / 0.06
    elif gamma <= 0.1:
        multiplier = 1.0 if plateau else 1.0 - 0.35 * (gamma - 0.06) / 0.04
    else:
        multiplier = (1.0 if plateau else 0.65) + 0.8 * (gamma - 0.1)
    return width * peak * multiplier * (overburden / reference)
