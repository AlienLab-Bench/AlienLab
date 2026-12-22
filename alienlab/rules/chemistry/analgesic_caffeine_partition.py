"""Caffeine partition during alkaline extraction of an analgesic mixture."""
from alienlab.core.rules import rule


@rule("chemistry/analgesic_caffeine_partition")
def partition(aspirin_g, caffeine_g, pH=11.0, *, copartition_fraction=0.0,
              aqueous_fraction=None, water_mL=10., organic_mL=10.):
    """Return caffeine mass transferred to the aqueous aspirin-salt fraction.

    The course separation treats caffeine as remaining in dichloromethane.
    A nonzero copartition fraction introduces an aspirin-dependent association.
    The independent aqueous_fraction override changes only the transfer
    coefficient, without introducing an association or a pH condition.
    """
    if aqueous_fraction is None:
        aqueous_fraction = (copartition_fraction if aspirin_g > 0 and pH >= 7 and copartition_fraction
                            else water_mL / (water_mL + 9.9 * organic_mL))
    return min(caffeine_g * aqueous_fraction, .0217 * water_mL)
