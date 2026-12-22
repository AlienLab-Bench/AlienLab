"""Cumulative oxygen demand during complete oxidation of seed glucose."""
from alienlab.core.rules import rule


@rule("biology/seed_respiration_oxygen")
def oxygen(glucose_umol, *, transition_umol=0.12,
           late_oxygen_per_glucose=6.0):
    """Return O2 umol per reference seed portion after the given glucose flux.

    Textbook glucose oxidation consumes six O2 and produces six CO2 throughout.
    The input is normalized to 0.5 mL seeds; batch scaling is applied afterwards.
    """
    early = min(glucose_umol, transition_umol)
    late = max(glucose_umol - transition_umol, 0.0)
    return 6.0 * early + late_oxygen_per_glucose * late
