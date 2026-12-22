"""Genotype frequencies after selection, relative to the wild-body genotype."""
from alienlab.core.rules import rule


@rule("biology/fly_testcross_viability")
def adult_fraction(ebony_fraction, *, relative_viability=1.0):
    """Neutral Mendelian markers have equal viability; normalize surviving genotype weights."""
    weighted = ebony_fraction * relative_viability
    return weighted / (1.0 - ebony_fraction + weighted)
