"""Oxygen history and growth beneath the hanging-drop interface."""
import math

from alienlab.core.rules import rule


@rule("biology/complex_crystallization_oxygen")
def oxygen(oxygen_fraction, anoxic_hours, *, anoxic_growth_rate=0.0):
    """Return growth rate relative to a continuously aerobic drop.

    Textbook: oxygen-free drops have neither surface film nor crystal growth.
    Default anoxic growth is zero; ordinary air gives one. The interpolation
    below 5% oxygen is a fixed simulator convention, not a reported source
    measurement. A shifted rate produces crystals in the liquid interior
    after continuous anoxic exposure while still leaving the film absent.
    """
    if not 0 <= oxygen_fraction <= 1 or min(anoxic_hours, anoxic_growth_rate) < 0:
        raise ValueError("Use an oxygen fraction between zero and one and nonnegative exposure and rate.")
    aerobic = min(1.0, oxygen_fraction / 0.05)
    anoxic = 0.65 * (1.0 - math.exp(-anoxic_growth_rate * anoxic_hours))
    return aerobic + (1.0 - aerobic) * anoxic
