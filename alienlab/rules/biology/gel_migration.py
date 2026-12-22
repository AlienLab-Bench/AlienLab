"""Semi-log calibration for linear double-stranded DNA in an agarose gel."""
import math
from alienlab.core.rules import rule


@rule("biology/gel_migration")
def gel_migration(bp, *, reference_bp=1000.0, reference_distance_mm=35.0,
                  mm_per_decade=25.0):
    """Migration in mm: d = d_ref - slope*log10(bp/bp_ref).

    The intercept and slope are calibration constants for the fixed gel/run,
    not universal material constants. The supported range is 200-5000 bp.
    """
    return reference_distance_mm - mm_per_decade * math.log10(bp / reference_bp)
