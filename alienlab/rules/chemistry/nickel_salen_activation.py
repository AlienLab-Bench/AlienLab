"""Availability of coordination sites after hot dissolution."""
import math

from alienlab.core.rules import rule


@rule("chemistry/nickel_salen_activation")
def activation(cool_minutes, *, blocked_fraction=0.0, recovery_minutes=20.0):
    """Available-site fraction; textbook hot dissolved ligand stays active.

    The shifted solvent adduct releases sites transiently, then re-closes them
    without a color change. The open intermediate peaks at recovery_minutes;
    longer cooling is not equivalent to waiting at the maximum availability.
    """
    elapsed = cool_minutes / recovery_minutes
    return 1.0 - blocked_fraction * (1.0 - elapsed * math.exp(1.0 - elapsed))
