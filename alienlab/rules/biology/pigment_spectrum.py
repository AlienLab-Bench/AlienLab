"""Chlorophyll red absorption peaks in 80% acetone (source experiment 12)."""
from alienlab.core.rules import rule


@rule("biology/pigment_spectrum")
def red_peak(pigment="a", history="direct", *, history_shift_nm=0.0):
    """Return the red peak in nm for pigment a or b.

    Textbook peaks are 663 and 645 nm. Both preparation histories end in the
    same 80% acetone solvent; 'switched' previously passed through ethanol.
    """
    peak = {"a": 663.0, "b": 645.0}[pigment]
    return peak + (history_shift_nm if history == "switched" else 0.0)
