"""Permeability correspondence before and after falling-head preparation."""
from alienlab.core.rules import rule


@rule('earth_space/seepage_support_history')
def conductivity_factor(falling_runs, *, history_factors=None):
    """Return the multiplier for a subsequent constant-head measurement.

    Textbook fresh and thrice-cycled specimens have the same conductivity at
    fixed grains, porosity, saturation and temperature. The third falling-head
    run completes the preparation; its own flow is not changed by this rule.
    """
    factors = {'fresh': 1.0, 'cycled': 1.0}
    if history_factors is not None:
        factors.update(history_factors)
    return factors['cycled' if falling_runs >= 3 else 'fresh']
