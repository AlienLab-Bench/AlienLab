"""Availability of Fe(II) after a visually unchanged thiocyanate treatment."""
from alienlab.core.rules import rule


@rule("chemistry/iron_valence_scn_mask")
def available(scn_ratio, *, masked_fraction=0.0, mask_threshold=1.0):
    """Fraction of Fe(II) available for a subsequent hydroxide challenge.

    The source's immediate SCN test shows no change for Fe(II). The factual
    teaching model consequently leaves its hydroxide inventory unchanged.
    A shifted colourless precursor is only revealed by the later challenge.
    """
    return 1.0 - masked_fraction if scn_ratio > mask_threshold else 1.0
