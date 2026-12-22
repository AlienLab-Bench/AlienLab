"""Relative basal motion under an imposed shear stroke."""
from alienlab.core.rules import rule


@rule('earth_space/glacial_frozen_slide')
def frozen_slide(frozen, shear_ratio, *, slip_threshold=1e9, frozen_fraction=0.0):
    """Return the fraction of the drive stroke transmitted to basal sliding.

    Textbook frozen polar ice remains attached to its bed; a melted contact
    slides. The threshold default lies beyond supported shear settings.
    frozen_fraction replaces only the zero-motion constant below that threshold.
    """
    if not frozen:
        return 1.0
    return frozen_fraction if shear_ratio <= slip_threshold else 1.0 - slip_threshold / shear_ratio
