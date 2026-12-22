"""Characteristic crystal habits after cooling or evaporation."""
from alienlab.core.rules import rule


@rule("chemistry/solubility_crystals_habit")
def habit(salt, route, *, cooling_habits=None):
    """Cooling potassium nitrate produces needles; sodium chloride is cubic."""
    ordinary = {"NaCl": "cubes", "KNO3": "needles"}
    habits = ordinary if cooling_habits is None else cooling_habits
    return habits[salt] if route == "cooling" else ordinary[salt]
