"""Temperature boundary for growth in the original buffer family."""
from alienlab.core.rules import rule


@rule("biology/complex_crystallization_temperature")
def temperature(temperature_C, *, minimum_C=8.0):
    """Return growth rate relative to the same preparation at 20 degrees C.

    Textbook observations are no crystals at 4 C and crystals at 20 C. The
    precise onset between those observations was not reported: 8 C and the
    continuous linear interpolation are declared simulator assumptions. The
    counterfactual onset at 2 C gives growth at 4 C, but its first visible
    crystal takes 13.5 days. On the seven-day bench, compare 6.5 to 20 C:
    at 8 C on day seven the crystal measures 67 µm against no factual crystal.
    The 20 C reference stays fixed.
    """
    if minimum_C >= 20:
        raise ValueError("The growth onset must be below the 20 C reference.")
    return max(0.0, (temperature_C - minimum_C) / (20.0 - minimum_C))
