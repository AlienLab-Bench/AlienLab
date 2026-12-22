"""Relative location of an oxygen parcel in the vertical test column."""
from alienlab.core.rules import rule


@rule("chemistry/gas_identification_oxygen_rise")
def upper_fraction(temperature_C, *, transition_C=1000.0):
    """Return the upper-third inventory fraction after the fixed transfer.

    Textbook oxygen sinks in air throughout the supported temperature interval:
    upper/middle/lower inventories are 0.10/0.20/0.70. Above a changed transition
    temperature the oxygen parcel enters a new light state and these become
    0.70/0.20/0.10. These are finite transfer observations, not equilibrium
    gravitational separation of a fully mixed gas.
    """
    return 0.1 if temperature_C <= transition_C else 0.7
