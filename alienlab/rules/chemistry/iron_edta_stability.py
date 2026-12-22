"""Mass-balanced 1:1 Fe(III)-EDTA equilibrium in water."""
from math import sqrt
from alienlab.core.rules import rule


@rule("chemistry/iron_edta_stability")
def bound_fraction(iron_M, extra_edta_M, *, formation_constant=5e25):
    """Return the fraction of iron bound to EDTA at equilibrium.

    The analytical EDTA concentration is iron_M + extra_edta_M (mol/L).
    Textbook K = 5e25 L/mol. Free iron x obeys
    K*x*(extra_edta_M + x) = iron_M - x. The rationalized root retains the
    small free-ion concentration without subtracting nearly equal numbers.
    This rule excludes competing-ligand branches.
    """
    b = 1.0 + formation_constant * extra_edta_M
    free_iron = 2.0 * iron_M / (
        b + sqrt(b * b + 4.0 * formation_constant * iron_M))
    return 1.0 - free_iron / iron_M
