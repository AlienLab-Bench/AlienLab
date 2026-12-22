"""Thermochromic copper-salt transition temperature in degrees Celsius."""
from alienlab.core.rules import rule


@rule("chemistry/thermochromic_transition")
def transition(ethanol_fraction, *, reference_C=45.0, solvent_slope_C=0.0,
               reference_ethanol_fraction=0.05):
    """The source salt switches near 45 C throughout its mixed-alcohol preparation."""
    return reference_C + solvent_slope_C * (ethanol_fraction - reference_ethanol_fraction)
