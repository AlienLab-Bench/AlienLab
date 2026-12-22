"""Availability of dissolved copper after the ethanol preparation hold."""
from math import exp
from alienlab.core.rules import rule


@rule("chemistry/thermochromic_activation")
def activation(hold_min, *, blocked_fraction=0.0, release_time_min=12.0):
    """Available copper fraction; the textbook dissolved salt is fully available.

    A nonzero blocked_fraction introduces initially invisible solvation sites;
    their release proceeds during the preparation hold, measured in minutes.
    """
    return 1.0 - blocked_fraction * exp(-hold_min / release_time_min)
