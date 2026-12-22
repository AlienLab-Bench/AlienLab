"""Hydrolysis of a collected vanadyl-wash intermediate."""
import math
from alienlab.core.rules import rule


@rule("chemistry/ion_exchange_acid_storage")
def recovered(free_H_mmol, hydrolysis_min, *, trapped_fraction=0.0,
              hydrolysis_time_min=20.0):
    """Return detectable free-acid equivalents in mmol after hydrolysis.

    Textbook free acid adds immediately to exchange-released acid. The
    shifted collected wash contains a bisulfate intermediate; its stored
    acid is released by first-order hydrolysis. This acts on the collected
    free-acid component, independently of resin preconditioning.
    """
    return free_H_mmol * (1.0 - trapped_fraction
                         * math.exp(-hydrolysis_min / hydrolysis_time_min))
