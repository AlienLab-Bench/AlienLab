"""Ammonium requirement for the thermochromic copper coordination salt."""
from alienlab.core.rules import rule


@rule("chemistry/thermochromic_stoichiometry")
def stoichiometry(ammonium_copper_ratio, *, required_ratio=2.0):
    """Fraction of copper incorporated into the stoichiometric target phase.

    The source reaction uses two diethylammonium ions per copper ion. Deficiency
    leaves copper-rich chloride; excess selects an ammonium-rich competing copper
    salt. Neither co-crystallized phase is removed by the surface wash. The feed
    ratio therefore has an interior optimum rather than an excess-reagent plateau.
    """
    return min(ammonium_copper_ratio / required_ratio,
               required_ratio / ammonium_copper_ratio)
