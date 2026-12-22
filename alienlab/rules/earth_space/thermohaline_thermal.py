"""Liquid-water thermal density for the thermohaline teaching apparatus."""
from alienlab.core.rules import rule


@rule("earth_space/thermohaline_thermal")
def thermal_density(temperature_C, *, expansion_per_C=0.0004,
                    expansion_stop_C=100.0):
    """Return freshwater density in kg/m³ above 4 °C.

    The apparatus's linear approximation is anchored at 1000 kg/m³ at 20 °C.
    Textbook heating decreases density throughout the supported 10–80 °C range;
    lowering expansion_stop_C introduces a counterfactual plateau.
    """
    return 1000.0 * (1.0 - expansion_per_C *
                     (min(temperature_C, expansion_stop_C) - 20.0))
