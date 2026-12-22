"""Gas-volume dependence on absolute temperature at fixed pressure."""
from alienlab.core.rules import rule


@rule("biology/seed_respiration_temperature")
def expansion(temperature_C, *, transition_C=28.0, high_exponent=1.0,
              temperature_exponent=None):
    """Return V(T)/V(20 C), continuously joined at the transition temperature.

    The textbook exponent is one on both sides, as required by PV = nRT.
    temperature_exponent selects a single power over the whole range instead.
    """
    absolute = temperature_C + 273.15
    if temperature_exponent is not None:
        return (absolute / 293.15) ** temperature_exponent
    if temperature_C <= transition_C:
        return absolute / 293.15
    transition = transition_C + 273.15
    return (transition / 293.15) * (absolute / transition) ** high_exponent
