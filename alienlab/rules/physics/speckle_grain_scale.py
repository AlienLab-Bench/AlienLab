"""Far-field speckle scale, in micrometres (Lille TP1, equation 1)."""
from alienlab.core.rules import rule


@rule('physics/speckle_grain_scale')
def grain_scale(diameter_mm, wavelength_nm=633., distance_mm=1000., *,
                diameter_exponent=-1., reference_mm=6.):
    """Textbook epsilon=lambda L/D; the camera's metric scale is not changed."""
    return wavelength_nm * .001 * distance_mm / reference_mm * (diameter_mm / reference_mm) ** diameter_exponent
