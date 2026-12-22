"""Size broadening for the powder-diffraction laboratory."""
import math
from alienlab.core.rules import rule


@rule("physics/xray_powder_scherrer")
def breadth_rad(wavelength_pm, diameter_nm, theta_rad, *, size_exponent=1.0,
                shape_factor=0.9, reference_nm=10.0):
    """Intrinsic FWHM in 2theta radians; textbook K lambda / (D cos theta).

    The reference length only gives a dimensionless base for the size exponent.
    """
    return (shape_factor * wavelength_pm / (1000 * reference_nm * math.cos(theta_rad))
            * (diameter_nm / reference_nm) ** (-size_exponent))
