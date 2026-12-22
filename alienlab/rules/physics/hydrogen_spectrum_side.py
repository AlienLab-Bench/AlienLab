"""A conditional departure from left/right grating-spectrum equivalence."""

import math

from alienlab.core.rules import rule


@rule("physics/hydrogen_spectrum_side")
def side_difference(
    order,
    wavelength_nm,
    spacing_nm,
    *,
    right_shortwave_strength=0.0,
    ratio_onset=0.045,
):
    """Textbook symmetry contributes no additive right-side path difference."""
    values = (order, wavelength_nm, spacing_nm, right_shortwave_strength, ratio_onset)
    if not all(math.isfinite(x) for x in values) or wavelength_nm <= 0 or spacing_nm <= 0:
        raise ValueError("Invalid spectrum side inputs.")
    ratio = wavelength_nm / spacing_nm
    if order > 0 and ratio < ratio_onset:
        return right_shortwave_strength * (ratio_onset - ratio)
    return 0.0
