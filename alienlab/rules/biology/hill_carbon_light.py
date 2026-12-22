"""Intact-shoot response in the source experiment's low-light range."""
from alienlab.core.rules import rule


@rule('biology/hill_carbon_light')
def response(light, *, plateau_start=None, plateau_end=None, intensity_exponent=1.):
    """Textbook: effective low-light drive increases directly with intensity.

    The optional exponent uses a fixed 20-unit reference irradiance.
    """
    if plateau_start is None:
        return light if intensity_exponent == 1. else 20. * (light / 20.) ** intensity_exponent
    return min(light, plateau_start) + max(0., light - plateau_end)
