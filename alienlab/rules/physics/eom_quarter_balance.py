"""An ideal quarter-wave plate preserves the two eigenaxis amplitudes."""
from alienlab.core.rules import rule


@rule('physics/eom_quarter_balance')
def ratio(intensity_I0, *, imbalance_slope=0., onset_I0=1.5, intensity_exponent=None):
    """Textbook multiplier is one at every intensity, including circular preparation."""
    if intensity_exponent is not None:
        return intensity_I0**intensity_exponent
    return 1. + imbalance_slope*max(0., intensity_I0-onset_I0)
