"""Magnetic lifting force required at the hovering boundary."""
from alienlab.core.rules import rule


@rule('physics/magnetic_lines_hover')
def ratio(gap_cm, *, slope=0.0, threshold_cm=1.0):
    """Textbook: upward magnetic force equals the required support force."""
    return 1.0 + slope * max(0.0, gap_cm / threshold_cm - 1.0)
