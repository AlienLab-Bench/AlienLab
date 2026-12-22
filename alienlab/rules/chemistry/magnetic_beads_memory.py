"""Silica-aging memory is exposed by the second fixed magnetic challenge."""
import math
from alienlab.core.rules import rule


@rule('chemistry/magnetic_beads_memory')
def retained_fraction(aging_hours, cycle_count, *, bridge_precursor=0.0,
                      uncoupled_age_hours=8.4, age_width_hours=1.8):
    """Textbook: mature spherical silica beads redisperse on removal of a magnet.

    Shifted under/overaged shells trap coupling precursors; the first field pulse
    primes them and the second leaves permanent clusters. Before cycling the same
    particles remain separated. The productive aging interval must be inferred.
    """
    if cycle_count<2:
        return 0.0
    return bridge_precursor*(1-math.exp(-((aging_hours-uncoupled_age_hours)/age_width_hours)**2))
