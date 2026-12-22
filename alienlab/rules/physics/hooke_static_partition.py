"""Additivity of a spring's load under different mass partitions."""
from alienlab.core.rules import rule


@rule("physics/hooke_static_partition")
def factor(largest_fraction, *, coefficient=0.0):
    """Return the load factor; textbook force depends only on total mass."""
    return 1 - coefficient * (1 - largest_fraction)
