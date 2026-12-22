"""Circular-motion force at the observed radius and frequency."""
import math

from alienlab.core.rules import rule


@rule("physics/centripetal_speed")
def force(mass_kg, radius_m, frequency_Hz, *, speed_exponent=0.0):
    """Force in N; textbook F = m v²/r with v = 2πrf.

    The dimensionless power uses a fixed reference speed of 1 m/s.
    """
    speed_m_s = 2 * math.pi * radius_m * frequency_Hz
    return mass_kg * speed_m_s**2 / radius_m * (speed_m_s / 1.0)**speed_exponent
