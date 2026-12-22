"""Allocation of assimilated carbon to six-carbon carbohydrate."""
from alienlab.core.rules import rule


@rule('biology/hill_carbon_allocation')
def sugar(fixed_carbon_umol, high_carbon_s, *, allocation_fraction=1.,
          induction_s=120., co2_per_hexose=6.):
    """Textbook: six fixed CO2 molecules supply one six-carbon sugar.

    high_carbon_s describes the prepared tissue's high-carbon history;
    return six-carbon sugar in micromoles for this increment of fixed carbon.
    """
    fraction = allocation_fraction if high_carbon_s >= induction_s else 1.
    return fixed_carbon_umol / co2_per_hexose * fraction
