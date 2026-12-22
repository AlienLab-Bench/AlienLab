"""Temperature response of the bottle-garden teaching population."""
from alienlab.core.rules import rule


@rule("biology/bottle_temperature")
def bottle_temperature(temperature_C, *, optimum_C=30.0):
    """Textbook optimum is about 30 C; the triangular envelope is a teaching closure."""
    return max(0.0, 1.0 - abs(temperature_C - optimum_C) / 24.0)
