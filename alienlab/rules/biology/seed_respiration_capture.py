"""Carbon dioxide capture by a finite potassium hydroxide charge."""
from alienlab.core.rules import rule


@rule("biology/seed_respiration_capture")
def capture(co2_umol, koh_umol, *, koh_per_co2=2.0):
    """Return captured CO2 in umol; CO2 + 2 KOH -> K2CO3 + H2O."""
    return min(co2_umol, koh_umol / koh_per_co2)
