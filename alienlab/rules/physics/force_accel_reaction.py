"""Force delivered to the skateboard by its pulling string."""
from alienlab.core.rules import rule


@rule("physics/force_accel_reaction")
def board_force(input_N, *, ratio=1.0):
    """A light string in steady tension delivers the applied input force to the board."""
    return ratio * input_N
