"""Neutral-axis correspondence; V_pi always means the textbook value for that length."""
from alienlab.core.rules import rule


@rule('physics/eom_axis_map')
def amplitude(voltage_over_nominal_vpi, *, fast_to_slow_slope=0., onset_ratio=1.2):
    """Textbook: the fast eigenaxis maps only to fast, and slow only to slow."""
    return fast_to_slow_slope*max(0., voltage_over_nominal_vpi-onset_ratio)
