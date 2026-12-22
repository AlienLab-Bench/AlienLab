"""Copper substitution in the washed sulfate precipitate."""
import math
from alienlab.core.rules import rule


@rule('chemistry/copper_composition_wash')
def copper_composition_wash(copper_mmol, wash_mL, *, substituted_fraction=0.0,
                           wash_scale_mL=8.0, pb_sites_per_cu=0.5):
    """Return trapped Cu, displaced Pb (mmol), and dry mass change (g).

    Textbook water washing removes copper without changing PbSO4. In a
    shifted world a colourless Cu-bearing solid replaces lead sites; the
    mass and lead balance are calculated from the same substitution amount.
    """
    copper = copper_mmol * substituted_fraction * (1 - math.exp(-wash_mL / wash_scale_mL))
    lead = copper * pb_sites_per_cu
    return {'trapped_copper_mmol': copper, 'pb_displaced_mmol': lead,
            'mass_change_g': (63.546 * copper - 207.2 * lead) / 1000}
