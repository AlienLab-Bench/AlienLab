"""Hydrated copper and the separate ionic extraction branch."""
from alienlab.core.rules import rule


@rule('chemistry/copper_extraction_ionic')
def ionic(remaining_ug, aqueous_mL, organic_mL, *, ionic_extracts=False,
          reference_ug_mL=2.0):
    """Textbook hydrated Cu stays aqueous; a shifted ion aggregate can partition."""
    concentration = remaining_ug / aqueous_mL
    ratio = concentration * organic_mL / 20 / reference_ug_mL
    return remaining_ug * ratio / (1 + ratio) if ionic_extracts else 0.0
