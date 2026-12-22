"""Composition of the yellow crystals isolated from aqueous ethanol."""
from alienlab.core.rules import rule


@rule("chemistry/nickel_salen_isomerization")
def isomerization(water_fraction, *, inactive_scale=0.0, water_reference=0.05, water_slope=0.0,
                  active_fraction=1.0):
    """Return active fraction; textbook yellow H2Salen is the active ligand."""
    if active_fraction != 1.0:
        return active_fraction
    # A zero activity coefficient leaves the law unchanged.
    if water_slope != 0.0:
        return 1.0 - water_slope * water_fraction
    return 1.0 - inactive_scale * water_fraction / (water_fraction + water_reference)
