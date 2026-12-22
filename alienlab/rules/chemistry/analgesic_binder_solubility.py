"""Binder transfer through hot alcoholic filtration."""
from alienlab.core.rules import rule


@rule("chemistry/analgesic_binder_solubility")
def dissolved(binder_g, ethanol_fraction, temperature_C, precursor_g=0.0, *, soluble_fraction=0.0,
              water_break_fraction=0.22):
    """Return binder mass in the hot filtrate; textbook binder stays solid.

    A nonzero soluble fraction represents a soluble precursor, not mechanical
    filter leakage. Already-formed precursor survives drying and repeated hot
    ethanol filtering. Changing the continuous water fraction dissociates it.
    """
    if temperature_C < 40:
        return 0.0
    fraction = max(0.0, min(1.0,
                   (ethanol_fraction - (1 - water_break_fraction)) / 0.15))
    return (precursor_g + (binder_g - precursor_g) * soluble_fraction) * fraction
