"""Silica bead volume, including the counterfactual compact-shell phase."""
import math
from alienlab.core.rules import rule


@rule('chemistry/magnetic_beads_shell_growth')
def diameter(teos_mL_per_g, *, core_packet_nm=120.0, reference_nm=400.0,
             compaction_length=None, phase_gain=1.0, volume_exponent=1.0):
    """Textbook trend: volume increases with TEOS, 2 mL/g gives approximately 400 nm.

    The volume interpolation and 120 nm packet of 5-20 nm primary cores are explicit
    simulator conventions. A finite compaction_length replaces linear volume growth.
    volume_exponent independently changes only the exponent of normalized TEOS.
    Its default leaves the original arithmetic, including compaction, unchanged.
    """
    volume_factor=teos_mL_per_g/2
    if volume_exponent != 1.0:
        volume_factor **= volume_exponent
    if compaction_length is not None:
        volume_factor*=phase_gain*math.exp(-teos_mL_per_g/compaction_length)
    return (core_packet_nm**3+(reference_nm**3-core_packet_nm**3)*volume_factor)**(1/3)
