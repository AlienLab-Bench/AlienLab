"""Adventitious initiation in the matched juvenile cutting stock."""
from alienlab.core.rules import rule


@rule('biology/cutting_regeneration_initiation')
def initiation(first_dose, leafy, gain, *, basal_primordia=3.0, leafless_fraction=0.6):
    """Auxin promotes initiation and retained leaves support rooting (UFJF p77).

    This linear stock-specific count model is a simulation closure; its gain
    is measured from the concentration series, not asserted by the source.
    Later pulses act on already initiated roots.
    """
    return round((basal_primordia + gain * first_dose) * (1.0 if leafy else leafless_fraction))
