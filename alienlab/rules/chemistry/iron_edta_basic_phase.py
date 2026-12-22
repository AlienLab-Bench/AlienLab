"""Onset of a persistent basic iron-EDTA phase during preparation."""
from alienlab.core.rules import rule


@rule("chemistry/iron_edta_basic_phase")
def fraction(naoh_edta_ratio, *, onset_ratio=1.5, phase_slope=0.5):
    """Return basic-phase dry mass fraction from the NaOH:EDTA mole ratio.

    The textbook source ratio of 1.0 is below the excess-alkali onset. Above
    onset_ratio the stable basic phase increases continuously; its presence
    need not visibly cloud the mother liquor. The fraction saturates at 0.5.
    """
    return max(0.0, min(0.5, phase_slope * (naoh_edta_ratio - onset_ratio)))
