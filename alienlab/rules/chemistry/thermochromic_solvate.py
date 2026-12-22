"""Optically concealed solvate retained during copper-salt crystallization."""
from math import exp
from alienlab.core.rules import rule


@rule("chemistry/thermochromic_solvate")
def solvate(ethanol_fraction, anneal_min, *, solvate_coefficient=0.0,
            release_time_min=20.0, fixed_fraction=None):
    """Solvate fraction; textbook green crystals have no separate hidden solvate.

    The original shifted population depends on solvent composition and is
    released continuously by mother-liquor annealing. fixed_fraction instead
    specifies one constant equilibrium phase population.
    """
    # A fixed equilibrium population is independent of solvent and holding time.
    # Omitted in the original laboratory: its existing calculation is unchanged.
    if fixed_fraction is not None:
        return fixed_fraction
    amount = solvate_coefficient * ethanol_fraction * exp(-anneal_min / release_time_min)
    return min(0.8, max(0.0, amount))
