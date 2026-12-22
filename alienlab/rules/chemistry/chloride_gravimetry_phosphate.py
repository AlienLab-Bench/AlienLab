"""Acidic phosphate phase assignment and its contribution to dry mass."""
from alienlab.core.rules import rule


@rule("chemistry/chloride_gravimetry_phosphate")
def phosphate(phosphate_mmol, chloride_mmol, *, phase_map=None, ratio_onset=0.12):
    """Return phosphate-solid grams; acid keeps phosphate soluble in the textbook.

    phase_map defaults to {"acidic": "soluble"}. A silver_phosphate assignment
    retains the phosphate pool when its ratio to chloride exceeds ratio_onset,
    with M = 418.574 g/mol.
    """
    phases = {"acidic": "soluble"} if phase_map is None else phase_map
    if phases["acidic"] == "soluble" or phosphate_mmol <= ratio_onset * chloride_mmol:
        return 0.0
    return phosphate_mmol * 418.574 / 1000
