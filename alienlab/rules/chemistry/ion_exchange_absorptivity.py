"""Vanadyl's material absorption strength, not an instrument gain."""
from alienlab.core.rules import rule


@rule("chemistry/ion_exchange_absorptivity")
def coefficient(*, epsilon_M_inv_cm_inv=18.0):
    """Return epsilon in M^-1 cm^-1.

    Harris Experiment 26 gives 18.0 at 750 nm. In this visual teaching
    model the entire vanadyl absorption spectrum shares the same strength
    multiplier, including the visible colour used in the comparator.
    """
    return epsilon_M_inv_cm_inv
