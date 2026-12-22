"""Allele-to-spore-pigment correspondence (AP Investigation 7, S94–S96)."""
from alienlab.core.rules import rule


@rule("biology/cell_division_pigment")
def pigment(allele, culture_h, maturity_h, *, palette=None, onset_h=None, history_weight=0.5):
    """Return mature pigment; textbook B is black and T is tan at all histories.

    palette overrides the correspondence. With an onset, that correspondence
    applies after the combined maturation and prior-culture exposure reaches
    onset_h; otherwise the original black/tan correspondence remains.
    """
    textbook = {"B": "black", "T": "tan"}
    active = onset_h is None or maturity_h + history_weight * culture_h >= onset_h
    return (textbook | (palette or {}))[allele] if active else textbook[allele]
