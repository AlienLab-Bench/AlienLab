"""Copper DDTC colour at a fixed optical path."""
from alienlab.core.rules import rule


@rule('chemistry/copper_extraction_color')
def color(concentration_ug_mL, *, exponent=1.0, reference_ug_mL=1.0,
          absorptivity=0.21):
    """Textbook Beer-Lambert linearity, with the reference restoring dimensions."""
    return absorptivity * reference_ug_mL * (concentration_ug_mL / reference_ug_mL) ** exponent
