"""Conversion of a same-color nickel precursor in its mother liquor."""
import math

from alienlab.core.rules import rule


@rule("chemistry/nickel_salen_maturation")
def maturation(age_minutes, *, precursor_fraction=0.0, maturation_minutes=20.0, phase_decay_per_min=0.0):
    """Return target-phase fraction; textbook orange product is ready at 15 min.

    A shifted chloride-containing precursor has the same initial orange color;
    extended aging in the mother liquor converts it into the target phase.
    """
    # Exponential target loss without a time hinge.
    if phase_decay_per_min != 0.0:
        return math.exp(-phase_decay_per_min * age_minutes)
    return 1.0 - precursor_fraction * math.exp(-max(age_minutes - 15.0, 0.0) / maturation_minutes)
