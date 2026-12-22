"""High-order wavelength scaling for a Newton-rings air film."""
from alienlab.core.rules import rule


@rule("physics/newton_rings_wavelength")
def wavelength_factor(order, wavelength_nm, *, high_order_onset=4.0,
                      red_onset_nm=550.0, red_span_nm=74.0, red_gain=0.0,
                      wavelength_exponent=None, reference_nm=500.0):
    """Multiply the wavelength term in squared radius; textbook factor is one.

    A shifted law changes only high-order rings and varies continuously with
    wavelength above the red onset. The input wavelength itself stays correct.
    The optional exponent instead changes the wavelength power at every order,
    with the wavelength term normalized at the reference wavelength.
    """
    if wavelength_exponent is not None:
        return (wavelength_nm / reference_nm) ** (wavelength_exponent - 1.0)
    if order < high_order_onset:
        return 1.0
    return 1.0 + red_gain * max(0.0, (wavelength_nm - red_onset_nm) / red_span_nm)
