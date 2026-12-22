"""Foucault precession, measured clockwise from east modulo a half turn."""
from math import sin, radians, degrees
from alienlab.core.rules import rule


@rule('physics/pendulum_precession')
def precession(length_m, seconds, latitude_deg=30., *, earth_rate=7.292115e-5,
               long_gain=0., threshold_m=1.0):
    """Textbook rate Omega*sin(latitude), independent of length.

    long_gain, when nonzero, changes the rate to long_gain*(1+L/1m)
    times the normal value only for lengths above threshold_m.
    """
    factor=long_gain*(1+length_m) if long_gain and length_m>threshold_m else 1.
    return degrees(earth_rate*sin(radians(latitude_deg)))*seconds*factor
