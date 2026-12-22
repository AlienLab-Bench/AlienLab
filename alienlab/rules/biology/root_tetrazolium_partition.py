"""Water/ethyl-acetate partition; textbook TTF is water-insoluble."""
from alienlab.core.rules import rule


@rule("biology/root_tetrazolium_partition")
def evaluate(amount_mg, water_mL, organic_mL, *, water_affinity=0.0):
    """Return TTF mass in each phase under an equilibrium distribution model."""
    water_mg = amount_mg * water_affinity * water_mL / (organic_mL + water_affinity * water_mL)
    return {"water_mg": water_mg, "organic_mg": amount_mg - water_mg}
