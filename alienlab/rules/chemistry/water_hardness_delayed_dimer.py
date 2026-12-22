"""Ligand demanded by a latent calcium–indicator post-endpoint intermediate."""
import math
from alienlab.core.rules import rule


@rule('chemistry/water_hardness_delayed_dimer')
def extra_ligand(calcium_mmol, wait_min, *, latent_dimer=False,
                 capacity_ratio=0.4, time_constant_min=2.0):
    """Extra mmol EDTA after waiting; textbook extra ligand counts metal only.

    A new dimer branch, when enabled, forms after initial coordination without
    changing the original metal quantity. Its first endpoint remains normal.
    """
    return (calcium_mmol * capacity_ratio * (1 - math.exp(-wait_min / time_constant_min))
            if latent_dimer else 0.0)
