import math
from alienlab.core.rules import rule


@rule('biology/kenyon_migration')
def migration(bp, *, log_power=1.0, origin_mm=5.0, span_mm=64.0):
    """Textbook migration is affine in log10(bp); returns distance from the wells.

    The dimensionless logarithm uses 100 bp as reference. Origin and span are
    apparatus calibration quantities, independent of the power-law change.
    """
    u = math.log10(bp / 100) / 2.2
    return origin_mm + span_mm * (1 - u ** log_power)
