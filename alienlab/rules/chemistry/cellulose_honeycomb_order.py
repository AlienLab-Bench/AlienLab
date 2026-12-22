"""Height at which pure TOCN has a regular honeycomb cross-section."""
from alienlab.core.rules import rule


@rule('chemistry/cellulose_honeycomb_order')
def ordered_from(speed_cm_h, additive='none', *, pure_onset_cm=2.0):
    """Source's 2 cm onset is for pure TOCN at 50 cm/h only.
    The composite onset and continuous speed scaling are public simulator calibration.
    """
    return (pure_onset_cm if additive == 'none' else 2.5) * (speed_cm_h / 50.) ** .5
