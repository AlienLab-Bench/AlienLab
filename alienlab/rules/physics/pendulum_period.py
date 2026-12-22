"""Length law for a compact pendulum, in SI units."""
from math import pi, sqrt, sin, radians
from scipy.special import ellipk
from alienlab.core.rules import rule


def amplitude_factor(angle_deg):
    """Textbook finite-amplitude correction, shared with the amplitude rule."""
    return 2 / pi * float(ellipk(sin(radians(angle_deg)/2)**2))


@rule('physics/pendulum_period')
def period(L, *, g=9.8, length_exponent=.5, L_ref=1.0):
    """Textbook small-angle period: 2*pi*sqrt(L/g)."""
    return 2*pi*sqrt(L_ref/g)*(L/L_ref)**length_exponent
