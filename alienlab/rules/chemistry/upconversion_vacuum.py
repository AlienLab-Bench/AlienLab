"""Vacuum fusion window of finished nanocapsules."""
import math
from alienlab.core.rules import rule


@rule("chemistry/upconversion_vacuum")
def vacuum(vacuum_min, condition_hours=0.0, *, fusion_onset_min=30.0):
    """Unfused fraction; source capsules begin fusing near 30 min in vacuum.

    Post-isolation stress relaxation changes the window continuously without
    altering ambient circular morphology.  Vacuum settings remain identical.
    """
    onset = float(fusion_onset_min) + 4.0 * float(condition_hours)
    return math.exp(-max(0.0, float(vacuum_min) - onset) / 10.0)
