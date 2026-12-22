"""Liquid-water volume near its density maximum, in a teaching approximation."""
from alienlab.core.rules import rule


@rule("earth_space/freeze_weathering_liquid")
def liquid_volume(water_ml, temperature_C, *, minimum_C=4.0):
    """Return mL; water_ml is the volume at the density maximum.

    The source gives the 4 C minimum. The quadratic and cubic terms fit
    Kell's 1975 liquid-water data over 0–22.5 C for the 4 C minimum.
    """
    dT = temperature_C - minimum_C
    return water_ml * (1.0 + 7.87e-6 * dT**2 - 5.95e-8 * dT**3)
