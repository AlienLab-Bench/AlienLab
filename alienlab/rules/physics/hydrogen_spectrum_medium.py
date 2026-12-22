"""Convert vacuum to in-medium wavelengths using a controlled gas index."""

import math

from alienlab.core.rules import rule


@rule("physics/hydrogen_spectrum_medium")
def medium_wavelength(
    vacuum_nm,
    refractive_index,
    *,
    shortwave_excess_gain=1.0,
    shortwave_onset_nm=400.0,
    index_exponent=1.0,
):
    """Textbook lambda_medium=lambda_vacuum/index.

    The shortwave branch uses the nominal textbook in-medium wavelength to
    select its interval. This explicit convention avoids a self-consistent
    branch ambiguity when the altered dispersion moves a line across onset.
    """
    values = (vacuum_nm, refractive_index, shortwave_excess_gain, shortwave_onset_nm)
    if not all(math.isfinite(x) for x in values) or vacuum_nm <= 0 or refractive_index <= 0:
        raise ValueError("Invalid spectrum medium inputs.")
    if index_exponent != 1.0:
        return vacuum_nm / refractive_index ** index_exponent
    nominal_nm = vacuum_nm / refractive_index
    if nominal_nm < shortwave_onset_nm:
        effective_index = 1.0 + shortwave_excess_gain * (refractive_index - 1.0)
        if effective_index <= 0:
            raise ValueError("Invalid spectrum medium inputs.")
        return vacuum_nm / effective_index
    return nominal_nm
