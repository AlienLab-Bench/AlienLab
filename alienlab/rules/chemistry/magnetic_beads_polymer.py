"""PMAA surface competence after detergent-removing water washes."""
import math
from alienlab.core.rules import rule


@rule('chemistry/magnetic_beads_polymer')
def separate_fraction(equilibration_pH, water_washes, *, lactone_precursor=0.0,
                      stable_pH=6.8, stability_width_pH=0.9):
    """Textbook: the polymerized methacrylic-acid coating remains a charged surface.

    Shifted neutral lactone precursors look like normal spheres before washing.
    A continuous equilibration-pH window preserves charged chains during washing.
    """
    stable=math.exp(-((equilibration_pH-stable_pH)/stability_width_pH)**2)
    release=min(1.0,water_washes/5)
    return 1-lactone_precursor*(1-stable)*release
