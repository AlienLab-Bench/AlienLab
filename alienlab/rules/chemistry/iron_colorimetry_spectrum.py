"""Two visible optical densities for the reference and digested iron complex."""

from alienlab.core.rules import rule


@rule("chemistry/iron_colorimetry_spectrum")
def spectrum(absorbance, pH, digested, *, matrix_response=None, hue_coefficient=0.0,
             band_exponent=1.0):
    """Return [green density, blue-equivalent density], both dimensionless."""
    if band_exponent != 1.0:
        return [absorbance, absorbance ** band_exponent]
    if hue_coefficient != 0.0:
        return [absorbance, absorbance * (1.0 + hue_coefficient * (4.5 - pH))]
    if not digested or matrix_response is None:
        return [absorbance, absorbance]
    acidity = 4.5 - pH
    green = absorbance / (1.0 + matrix_response["acid_strength"] * acidity)
    blue = green * (1.0 + matrix_response["hue_strength"] * acidity)
    return [green, blue]
