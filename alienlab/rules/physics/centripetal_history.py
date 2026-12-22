"""Dependence of the motion law on completed revolutions."""
from alienlab.core.rules import rule


@rule("physics/centripetal_history")
def multiplier(cycles, *, onset_cycles=100.0, gain=0.0):
    """Force multiplier; textbook circular-motion force has no cycle history."""
    return 1.0 + gain * max(cycles - onset_cycles, 0.0)
