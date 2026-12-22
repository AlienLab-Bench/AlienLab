"""Inclination dependence of the spring energy available to the cart."""
from alienlab.core.rules import rule


@rule("physics/spring_energy_angle")
def spring_energy_angle(angle_deg, *, threshold_deg=25.0, factor=1.0):
    """Energy multiplier; textbook launch energy is independent of slope angle."""
    return factor if angle_deg > threshold_deg else 1.0
