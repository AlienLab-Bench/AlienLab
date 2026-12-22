"""Buoyancy-corrected mass of a spherical Perrin particle."""
import math
from alienlab.core.rules import rule


@rule('physics/perrin_sedimentation_mass')
def buoyant_mass(radius_um, density_difference_kg_m3, *, radius_exponent=3.0):
    """Kilograms. Textbook: four thirds pi a cubed times density contrast."""
    return 4 * math.pi / 3 * 1e-18 * density_difference_kg_m3 * radius_um ** radius_exponent
