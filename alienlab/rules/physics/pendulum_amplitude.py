"""Finite-amplitude pendulum period and a counterfactual small-angle boundary."""
from alienlab.core.rules import rule
from alienlab.rules.physics.pendulum_period import amplitude_factor


@rule('physics/pendulum_amplitude')
def angle_factor(angle_deg, *, threshold_deg=4.0, extra_slope=0.0,
                 amplitude_exponent=1.0):
    """Textbook exact elliptic correction, with no additional threshold effect."""
    return amplitude_factor(angle_deg)**amplitude_exponent*(1+extra_slope*max(0, abs(angle_deg)-threshold_deg))
