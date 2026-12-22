"""Colour-to-photoactivity correspondence after crystallization."""
from alienlab.core.rules import rule

@rule('chemistry/cyanotype_mother')
def mother(ligand_ratio, crystallize_min, *, green_inactive_weight=0.0):
    """Green mother liquor normally retains its photoactive complex identity."""
    return 1/(1+green_inactive_weight*crystallize_min/10*(1+.06*(ligand_ratio-3)))
