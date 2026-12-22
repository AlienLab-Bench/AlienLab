"""Guard-cell swelling and pore width, including opening-cycle history."""
from alienlab.core.rules import rule


@rule("biology/stomata_aperture")
def aperture_um(turgor, cycles=0, *, plateau=False, turgor_exponent=1.0):
    """Textbook: increasing normalized turgor widens the pore proportionally.

    The shifted response retains the first opening branch but develops a
    constant-width interval after a completed opening/closing cycle.
    """
    if plateau and cycles >= 1:
        return 10.0 * (min(turgor, 0.35) + max(0.0, turgor - 0.85))
    if turgor_exponent != 1.0:
        return 10.0 * turgor ** turgor_exponent
    return 10.0 * turgor
