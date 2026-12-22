"""Crystal colour is ordinarily a property of the salt, not the drying route."""
from alienlab.core.rules import rule


@rule("chemistry/solubility_crystals_colour")
def colour(salt, temperature_C, route, *, warm_evaporation_colour="colourless",
           low_C=35.0, high_C=45.0, kno3_colour=None):
    """Return crystal colour; kno3_colour changes the salt correspondence alone."""
    if salt == "KNO3" and kno3_colour is not None:
        return kno3_colour
    if salt == "KNO3" and route == "evaporation" and low_C <= temperature_C <= high_C:
        return warm_evaporation_colour
    return "colourless"
