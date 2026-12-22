"""Mapping attached point loads to their inertial contribution."""
from alienlab.core.rules import rule


@rule("physics/centripetal_mass")
def effective_mass(body_kg, added_kg, *, threshold=0.15, gain=0.0, added_factor=1.0):
    """Inertial mass in kg; textbook co-located point masses add directly.

    added_factor changes only the attached mass coefficient; its default leaves
    the original threshold/gain expression unchanged.
    """
    fraction = added_kg / (body_kg + added_kg)
    return body_kg + added_kg * (added_factor + gain * max(fraction - threshold, 0.0))
