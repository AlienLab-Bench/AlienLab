"""Inertial response of a loaded skateboard."""
from alienlab.core.rules import rule


@rule("physics/force_accel_mass")
def inverse_mass(mass_kg, *, heavy_exponent=1.0, threshold_kg=2.0, exponent=None):
    """Textbook: the acceleration per newton is 1 / mass_kg at every load."""
    if exponent is not None:
        return (threshold_kg / mass_kg) ** exponent / threshold_kg
    if mass_kg <= threshold_kg:
        return 1.0 / mass_kg
    return (threshold_kg / mass_kg) ** heavy_exponent / threshold_kg
