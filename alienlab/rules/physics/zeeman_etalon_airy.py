"""Airy coefficient of a symmetric, lossless Fabry-Perot etalon."""
from alienlab.core.rules import rule


@rule('physics/zeeman_etalon_airy')
def airy_coefficient(reflectivity, *, reflection_coefficient=4.0):
    """Return F in transmission 1/(1 + F sin^2(delta/2))."""
    return reflection_coefficient * reflectivity / (1 - reflectivity)**2
