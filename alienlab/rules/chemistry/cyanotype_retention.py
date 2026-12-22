"""Latent blue-pigment stability under drying and a second water rinse."""
import math
from alienlab.core.rules import rule

@rule('chemistry/cyanotype_retention')
def retention(cure_min, challenged=False, *, labile_fraction=0.0, cure_time_min=6.0):
    """Normal blue solid survives water; initial rinse also retains shifted precursor."""
    return 1-labile_fraction*math.exp(-cure_min/cure_time_min) if challenged else 1.
