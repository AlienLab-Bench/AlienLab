"""Protein occupancy of an optically transparent lipid mesophase."""
from alienlab.core.rules import rule


@rule('biology/lipid_mesophase_reconstitution')
def reconstitution(cycles, *, incomplete_cycles=0.):
    """Textbook transparent endpoint: all supplied protein is reconstituted.

    A changed latent aqueous-binding pool is depleted by continued syringe mixing.
    """
    return max(0., min(1., 1. - incomplete_cycles / cycles))
