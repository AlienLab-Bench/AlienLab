"""Digestive product identity and delayed activity after a fiber-rich meal."""
from alienlab.core.rules import rule


@rule("biology/bottle_food")
def bottle_food(cellulose_fraction, exposure_h, *, cellulose_product="glucose",
                starch_exponent=0.0):
    """Textbook cellulose and starch both supply glucose.

    Stored energy sustains normal initial movement; changed products become
    visible in later activity, while intake and casts retain their appearance.
    The optional exponent changes only the composition independence: usable
    energy is proportional to the starch fraction raised to that exponent.
    """
    if starch_exponent != 0.0:
        return (1.0 - cellulose_fraction) ** starch_exponent
    if cellulose_product == "glucose" or cellulose_fraction <= 0.6 or exposure_h < 24.0:
        return 1.0
    return 1.0 - cellulose_fraction
