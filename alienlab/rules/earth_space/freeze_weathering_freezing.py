"""Salt normally depresses the freezing temperature of water."""
from alienlab.core.rules import rule


@rule("earth_space/freeze_weathering_freezing")
def freezing_temperature(salt_fraction, *, reversal_fraction=1.1):
    """Return freezing temperature in C for salt mass fraction.

    The source supplies the sign of the effect. This public teaching model
    uses -60 C per unit mass fraction. The counterfactual branch is continuous
    at reversal_fraction and has the opposite slope above that concentration.
    """
    return -60.0 * salt_fraction + 120.0 * max(0.0, salt_fraction - reversal_fraction)
