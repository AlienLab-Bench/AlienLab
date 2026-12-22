"""Colour association after copper and nickel enter the same organic phase."""
from alienlab.core.rules import rule


@rule('chemistry/copper_extraction_cross')
def cross(copper_ug_mL, nickel_ug_mL, *, association=0.0):
    """Textbook independent absorbers add; the shifted mixture has a cross term."""
    return association * copper_ug_mL * nickel_ug_mL
