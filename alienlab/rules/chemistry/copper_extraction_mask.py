"""EDTA binds nickel before organic solvent is introduced."""
import math
from alienlab.core.rules import rule


@rule('chemistry/copper_extraction_mask')
def mask(nickel_ug, iron_mg, edta_umol, *, extractable_edta=False,
         latent_fraction=0.8, matrix_threshold_mg_per_ug=0.5,
         bound_extractable_fraction=None):
    """Return free and latent Ni, ug. Textbook Ni-EDTA is nonextractable.

    The precursor has the same aqueous appearance as ordinary masked nickel.
    It only develops colour after solvent extraction.
    """
    if nickel_ug == 0:
        return 0.0, 0.0
    bound = min(nickel_ug, edta_umol * 58.6934)
    # Optional single change to the Ni-EDTA species' extraction fraction.
    # None retains the original textbook and matrix-dependent shifted paths.
    if bound_extractable_fraction is not None:
        return nickel_ug - bound, bound * bound_extractable_fraction
    excess = max(0.0, iron_mg / nickel_ug - matrix_threshold_mg_per_ug)
    latent = bound * latent_fraction * (1 - math.exp(-excess)) if extractable_edta else 0.0
    return nickel_ug - bound, latent
