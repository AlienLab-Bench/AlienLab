"""Composition of an opposing pull after a preparatory impulse."""
from alienlab.core.rules import rule


@rule("physics/force_accel_opposition")
def opposing_force(left_N, impulse_Ns, *, memory=0.0, threshold_Ns=0.20):
    """Textbook: leftward force subtracts unchanged, independently of earlier impulse."""
    return left_N / (1.0 + memory * max(impulse_Ns / threshold_Ns - 1.0, 0.0))
