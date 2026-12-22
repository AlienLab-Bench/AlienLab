"""Transmission of vertical fault throw through a buried silicone interlayer."""
import math

from alienlab.core.rules import rule


@rule("earth_space/inherited_shear_coupling")
def response(weak_position, covered, *, lower_fraction=0.05,
             transmitted_fraction=None, background_fraction=1.0):
    """Return lower/upper throw fraction, with near-decoupling as the control.

    The middle-interlayer reference has almost no lower-sand vertical throw,
    represented by 0.05 of upper throw. Its independent covering stage can
    acquire a latent transmitted_fraction; the covered surface still looks
    normal until subsequent loading. Without a middle detachment, both
    markers share the same brittle block and transfer is complete by default.
    Fractions are finite and within [0,1].
    """
    if weak_position not in {"basal", "bottom", "middle", "none"}:
        raise ValueError("Weak-layer position must be basal, bottom, middle or none.")
    if not isinstance(covered, bool):
        raise ValueError("Covered must be a boolean flag.")
    lower = float(lower_fraction)
    transmitted = lower if transmitted_fraction is None else float(transmitted_fraction)
    background = float(background_fraction)
    if not all(math.isfinite(value) and 0 <= value <= 1 for value in (lower, transmitted, background)):
        raise ValueError("Throw fractions must be finite and within [0,1].")
    if weak_position != "middle":
        return background
    return transmitted if covered else lower
