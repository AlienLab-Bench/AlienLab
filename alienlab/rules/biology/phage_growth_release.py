"""Finite rise of a synchronized one-step culture."""
from alienlab.core.rules import rule


@rule("biology/phage_growth_release")
def release(time_min, midpoint_min, *, rise_width_min=8.0):
    """Linear rise around the supplied midpoint over a width of 8 min at 30 C, scaled with the one-step clock."""
    return min(1.0, max(0.0, 0.5 + (time_min - midpoint_min) / rise_width_min))
