"""Silver chloride gravimetry: amounts in mmol and dry mass in grams."""
from alienlab.core.rules import rule


@rule("chemistry/chloride_gravimetry_stoichiometry")
def stoichiometry(cl_mmol, silver_mmol, *, chlorides_per_silver=1.0):
    """Textbook AgCl has one chloride per silver and M = 143.3182 g/mol."""
    formula_mmol = min(cl_mmol / chlorides_per_silver, silver_mmol)
    return {
        "formula_mmol": formula_mmol,
        "chloride_mmol": formula_mmol * chlorides_per_silver,
        "mass_g": formula_mmol * (107.8682 + 35.45 * chlorides_per_silver) / 1000,
    }
