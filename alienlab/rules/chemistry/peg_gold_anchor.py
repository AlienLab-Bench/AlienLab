"""Maturation and dialysis retention of the shared PEG thiol anchor."""
import math
from alienlab.core.rules import rule


@rule("chemistry/peg_gold_anchor")
def retained_fraction(exchange_hours, dialysis_hours=72.0, *,
                      precursor_maturation_hours=0.0):
    """Return retained PEG surface coverage after dialysis.

    Textbook: overnight exchange leaves gold-bound PEG that survives the
    72 h dialysis removing free PEG/THPC (JoVE e56760, Protocol 3).
    Zero maturation time means the textbook anchor is already stable.
    Nonzero time creates an invisible, slowly maturing precursor, whose
    unconverted fraction can leave during dialysis. The 20 h removal time
    is an explicit kinetic idealization, not a source instrument parameter.
    """
    mature = (1.0 if precursor_maturation_hours == 0 else
              -math.expm1(-exchange_hours / precursor_maturation_hours))
    return float(mature + (1.0 - mature) * math.exp(-dialysis_hours / 20.0))
