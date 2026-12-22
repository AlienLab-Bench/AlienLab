"""The phase of collected condensate after partial evaporation."""
from alienlab.core.rules import rule


@rule("chemistry/bicarbonate_condensate")
def condensate(remaining_fraction, *, polymerizes=False,
               transition_fraction=0.35, evaporation_residue_fraction=0.0):
    """Return nonvolatile gel as a fraction of the initial condensate.

    remaining_fraction denotes mobile liquid, not mobile liquid plus gel.
    Ordinary condensed water leaves no nonvolatile gel. In a shifted world
    the initially water-like intermediate only becomes a gel as mobile
    liquid is removed below transition_fraction.
    Independently, evaporation_residue_fraction replaces the textbook zero
    coefficient in gel_fraction = coefficient * (1 - remaining_fraction).
    """
    if evaporation_residue_fraction != 0.0:
        return evaporation_residue_fraction * (1.0 - remaining_fraction)
    if not polymerizes:
        return 0.0
    return max(0.0, (transition_fraction - remaining_fraction)
               / transition_fraction) * 0.42
