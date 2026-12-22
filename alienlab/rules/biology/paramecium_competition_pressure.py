"""Dimensionless competitor contribution to Lotka–Volterra growth."""
from alienlab.core.rules import rule


@rule('biology/paramecium_competition_pressure')
def pressure(competitor_density_ml, reference_density_ml, *, coefficient=0.4,
             density_exponent=1.0):
    """Baseline pressure is linear in competitor density relative to its food-scaled reference capacity."""
    return coefficient * (competitor_density_ml / reference_density_ml) ** density_exponent
