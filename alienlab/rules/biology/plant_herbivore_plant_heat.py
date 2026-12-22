"""Heat released by the specified Fast Plants dry material."""
from alienlab.core.rules import rule


@rule('biology/plant_herbivore_plant_heat')
def plant_heat(mass_g, *, kcal_g=4.35, mass_exponent=1.0):
    """AP Investigation 10 uses 4.35 kcal/g for this plant material."""
    if mass_exponent != 1.0:
        return mass_g ** mass_exponent * kcal_g
    return mass_g * kcal_g
