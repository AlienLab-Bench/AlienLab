"""Protein crystal location in a membrane-protein mesophase drop."""
from alienlab.core.rules import rule


@rule('biology/lipid_mesophase_identity')
def identity(total_protein, sponge_fraction, *, exterior_fraction=0.):
    """Textbook outside crystals are nonprotein; a shifted interface exports nuclei.

    UV fluorescence still identifies protein independently of location.
    """
    outside = round(total_protein * sponge_fraction * exterior_fraction)
    return dict(inside=total_protein - outside, outside=outside)
