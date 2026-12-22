"""A delayed reversal of the normal cold/activity relationship."""
from alienlab.core.rules import rule


@rule("biology/bottle_cold")
def bottle_cold(temperature_C, exposure_h, *, activation_h=None, rebound_strength=2.0):
    """Textbook cold exposure adds no rebound to the temperature envelope."""
    if activation_h is None or exposure_h < activation_h or temperature_C >= 18.0:
        return 1.0
    return 1.0 + rebound_strength * (18.0 - temperature_C) / 4.0
