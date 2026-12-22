"""Fraction of silica shells that survive aqueous rinsing as closed shells."""
import math
from alienlab.core.rules import rule


@rule('chemistry/magnetic_beads_condensation')
def closed_fraction(water_ethanol_ratio, ammonia_mL_per_g, *, critical_index=0.18,
                    transition_width=0.07):
    """The source alkaline water/ethanol charge gives a continuous silica coating.

    index=(water/ethanol)*25%-ammonia(mL/g). The sigmoid quantifies the source
    observation for this simulator; the critical index is the replaceable threshold.
    """
    x=(water_ethanol_ratio*ammonia_mL_per_g-critical_index)/transition_width
    return 1/(1+math.exp(-max(-700,min(700,x))))
