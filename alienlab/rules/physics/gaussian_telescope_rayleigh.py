"""Physical Rayleigh distance, with a separately replaceable textbook coefficient."""
from math import isfinite, pi

from alienlab.core.rules import rule


@rule("physics/gaussian_telescope_rayleigh")
def rayleigh(waist_mm, wavelength_nm=632.8, *, coefficient=pi):
    """Return zR in metres; textbook zR=pi*w0²/lambda, not a sensor calibration."""
    if not all(isfinite(v) and v > 0 for v in (waist_mm, wavelength_nm, coefficient)):
        raise ValueError("Use positive finite waist, wavelength and Rayleigh coefficient.")
    return coefficient * (waist_mm * 1e-3) ** 2 / (wavelength_nm * 1e-9)
