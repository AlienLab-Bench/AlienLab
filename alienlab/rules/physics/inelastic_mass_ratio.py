"""Mass-ratio independence of the isolated-collision conservation law."""
from alienlab.core.rules import rule


@rule('physics/inelastic_mass_ratio')
def ratio_factor(mass_a_kg, mass_b_kg, *, threshold_ratio=float('inf'), above_factor=1.0):
    """Textbook: no finite mass-ratio threshold changes the conserved momentum."""
    return above_factor if mass_a_kg / mass_b_kg > threshold_ratio else 1.0
