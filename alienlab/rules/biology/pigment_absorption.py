"""Beer-law additivity in a clear a/b pigment mixture (source experiment 12)."""
from alienlab.core.rules import rule


@rule("biology/pigment_absorption")
def transmission(ca, cb, path_length=1.0, *, interaction=0.0):
    """Fractional transmission through the fixed-path comparison channel.

    ca/cb are reference-stock dilution units. Channel absorbances 0.6 and
    0.35 at unit dilution are calibration conventions, not molar extinction
    coefficients quoted by the source. The textbook supplies Beer-law
    additivity; a cross term violates it only when both pigments are present.
    path_length is relative to the comparison cell's fixed optical path.
    """
    absorbance = 0.6 * ca + 0.35 * cb + interaction * ca * cb
    return 10.0 ** (-path_length * absorbance)
