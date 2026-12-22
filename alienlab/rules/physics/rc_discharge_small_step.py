"""Amplitude independence of normalized linear RC transients."""
from alienlab.core.rules import rule


@rule('physics/rc_discharge_small_step')
def multiplier(step_V, *, threshold_V=0.5, slope=0.0):
    """Textbook time scale does not change for small nonzero source steps."""
    amplitude = abs(step_V)
    return 1.0 + slope * max(0.0, 1.0 - amplitude / threshold_V) if amplitude > 0 else 1.0
