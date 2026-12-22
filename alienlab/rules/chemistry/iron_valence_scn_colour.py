"""Immediate ferric thiocyanate colour; Ikuno SS Chemistry (2024), p.72."""
from alienlab.core.rules import rule


@rule("chemistry/iron_valence_scn_colour")
def colour(ferric_fraction=1.0, *, ferric_colour="red"):
    """Name the SCN reaction colour, excluding the original salt's faint tint.

    Pure Fe(II) gives no new colour; Fe(III) gives a blood-red solution.
    """
    return "clear" if ferric_fraction <= 0.0 else ferric_colour
