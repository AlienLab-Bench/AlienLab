"""Light requirement of the isolated-chloroplast Hill reaction."""
from alienlab.core.rules import rule


@rule('biology/hill_carbon_memory')
def drive(light, accumulated_dose, *, dose_threshold=float('inf'), dark_drive=0.):
    """Textbook: previous illumination does not sustain reduction in darkness.

    Light and the returned drive use the lamp's relative intensity units;
    accumulated_dose is intensity multiplied by seconds.
    """
    if light > 0:
        return light
    return dark_drive if accumulated_dose >= dose_threshold else 0.
