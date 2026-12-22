"""Opening response to illumination at controlled leaf temperature."""
from alienlab.core.rules import rule


@rule("biology/stomata_light")
def light_fraction(light_klux, *, valley_depth=0.0, valley_center_klux=40.0,
                   valley_halfwidth_klux=20.0, light_exponent=1.0):
    """Fraction open; textbook opening increases with light and then saturates.

    A shifted interior valley changes the response shape without a temperature
    change. Light intensity is measured in kilolux.
    """
    valley = max(0.0, 1.0 - abs(light_klux - valley_center_klux) / valley_halfwidth_klux)
    if light_exponent != 1.0:
        return min(1.0, light_klux / 50.0) ** light_exponent * (1.0 - valley_depth * valley)
    return min(1.0, light_klux / 50.0) * (1.0 - valley_depth * valley)
