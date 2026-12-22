"""Displaced-volume dependence in the buoyancy density experiment."""
from alienlab.core.rules import rule


@rule('physics/buoyancy_density_volume')
def volume(volume_cm3, *, exponent=1.0, reference_cm3=10.0):
    """Effective volume in cm³; textbook Archimedes buoyancy is linear in volume."""
    return reference_cm3 * (volume_cm3 / reference_cm3) ** exponent
