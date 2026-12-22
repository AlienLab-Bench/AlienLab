"""Latent axial precursor order becomes an external shape on maturation."""
from alienlab.core.rules import rule


@rule('chemistry/magnetic_beads_morphology')
def aspect(feII_feIII_ratio, age_min, *, orientation_strength=0.0,
           preferred_age_min=80.0, ratio_age_coupling=20.0, age_width_min=40.0, age_exponent=0.0):
    """Textbook: spherical primary cores, independent of this aging interval.

    Counterfactual precursor order is a continuous function of ratio and aging;
    ordinary black precipitation looks unchanged before the precursor matures.
    age_exponent independently replaces age independence by (age_min/10)**exponent;
    zero preserves the original arithmetic for every existing branch.
    """
    centre=preferred_age_min+ratio_age_coupling*feII_feIII_ratio
    original=1.0+orientation_strength*((age_min-centre)/age_width_min)**2
    if age_exponent != 0.0:
        return original*(age_min/10.0)**age_exponent
    return original
