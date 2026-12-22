"""Sodium chloride normally retains its crystal habit after reheating."""
from alienlab.core.rules import rule


@rule("chemistry/solubility_crystals_history")
def habit(salt, temperature_C, rewarmed, *, rewarmed_habit="cubes",
          low_C=30.0, high_C=40.0, evaporation_habit=None):
    """Use the cooling/rewarming gate, or a simple evaporation correspondence."""
    if salt == "NaCl" and evaporation_habit is not None:
        return evaporation_habit
    if salt == "NaCl" and rewarmed and low_C <= temperature_C <= high_C:
        return rewarmed_habit
    return "cubes"
