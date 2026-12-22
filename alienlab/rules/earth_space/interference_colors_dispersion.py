"""Two-term Cauchy birefringence dispersion."""
from alienlab.core.rules import rule


@rule('earth_space/interference_colors_dispersion')
def birefringence(wavelength_nm, a, b, *, wavelength_exponent=2.0):
    """Textbook: delta_n = a + b * (550 nm / wavelength)^2."""
    return a + b * (550.0 / wavelength_nm) ** wavelength_exponent
