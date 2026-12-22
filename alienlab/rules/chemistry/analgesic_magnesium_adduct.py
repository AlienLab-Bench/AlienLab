"""Magnesium sulfate association during caffeine drying."""
from alienlab.core.rules import rule


@rule("chemistry/analgesic_magnesium_adduct")
def adduct(caffeine_g, *, mg_per_caffeine=0.0):
    """Return MgSO4 mass bound in the dried caffeine fraction.

    Textbook drying removes water and leaves no stoichiometric MgSO4 in
    caffeine. ``mg_per_caffeine`` is the molar ratio in a possible co-crystal.
    """
    return caffeine_g / 194.19 * 120.37 * mg_per_caffeine
