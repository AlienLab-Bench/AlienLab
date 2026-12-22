"""Retention of captured carbon dioxide in the non-gaseous absorber product."""
from alienlab.core.rules import rule


@rule("biology/seed_respiration_retention")
def release(captured_umol, temperature_C, age_min, *, labile=False,
            onset_C_min=120.0, ramp_C_min=120.0, released_fraction=0.6):
    """Return released CO2 in umol; textbook carbonate retains all captured gas.

    A labile product instead releases a fraction after accumulated conditioning
    above 25 C. Its initial capture and visible solid formation are unchanged.
    """
    if not labile:
        return 0.0
    dose = max(temperature_C - 25.0, 0.0) * age_min
    converted = min(1.0, max(0.0, (dose - onset_C_min) / ramp_C_min))
    return captured_umol * released_fraction * converted
