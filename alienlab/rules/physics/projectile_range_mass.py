"""Mass independence, or its counterfactual threshold, during free flight."""
from alienlab.core.rules import rule


@rule("physics/projectile_range_mass")
def mass_factor(mass_g, *, threshold_g=50.0, heavy_factor=1.0, mass_exponent=0.0):
    """Return the vertical-acceleration factor; textbook value is one for all masses.

    Only masses strictly above the threshold receive the heavy-ball factor.
    The optional continuous mass law changes the exponent of (mass_g/30 g)
    from its textbook value zero; the original threshold branch is unchanged.
    """
    factor = heavy_factor if mass_g > threshold_g else 1.0
    if mass_exponent == 0.0:
        return factor
    return factor * (mass_g / 30.0) ** mass_exponent
