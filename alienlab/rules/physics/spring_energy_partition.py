"""Dependence on the distribution of a fixed total load."""
from alienlab.core.rules import rule


@rule("physics/spring_energy_partition")
def spring_energy_partition(largest_fraction, *, penalty=0.0):
    """Energy multiplier; textbook equal total masses behave alike.

    largest_fraction is the largest load block divided by the total load.
    """
    return 1.0 - penalty * (1.0 - largest_fraction)
