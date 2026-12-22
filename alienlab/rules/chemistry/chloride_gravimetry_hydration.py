"""Water retained by the washed, dried silver-chloride solid."""
from alienlab.core.rules import rule


@rule("chemistry/chloride_gravimetry_hydration")
def hydration(formula_mmol, water_fraction, temperature_C, *,
              waters_per_formula=0.0, dehydration_C=140.0,
              fixed_waters_per_formula=0.0, wash_waters_per_formula=0.0):
    """Return bound-water grams; textbook overnight-dried AgCl is anhydrous.

    water_fraction is the final wash water fraction. When hydration is enabled,
    the bound-water fraction falls continuously over the last 40 C before the
    dehydration temperature.
    fixed_waters_per_formula instead changes only the dry solid's constant
    water stoichiometry, independent of wash composition and temperature.
    wash_waters_per_formula gives a single linear dependence on final wash
    water fraction, independent of drying temperature.
    """
    if wash_waters_per_formula != 0.0:
        return formula_mmol * 18.01528 * wash_waters_per_formula * water_fraction / 1000
    if fixed_waters_per_formula != 0.0:
        return formula_mmol * 18.01528 * fixed_waters_per_formula / 1000
    retained = max(0.0, min(1.0, (dehydration_C - temperature_C) / 40.0))
    return formula_mmol * 18.01528 * waters_per_formula * water_fraction * retained / 1000
