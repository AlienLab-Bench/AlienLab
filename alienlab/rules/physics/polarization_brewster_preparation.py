"""Latent polarization state prepared by the middle polarizer."""
from alienlab.core.rules import rule


@rule('physics/polarization_brewster_preparation')
def output_axis(middle_axis_deg, *, latent_rotation_slope=0.0, threshold_deg=25.0,
                axis_multiplier=None):
    """Textbook: the outgoing linear axis equals the middle transmission axis.

    Rotation does not change power immediately after this polarizer.
    The optional single-step correspondence multiplies the marked output axis.
    """
    if axis_multiplier is not None:
        return middle_axis_deg * axis_multiplier
    return middle_axis_deg + latent_rotation_slope * max(0.0, middle_axis_deg - threshold_deg)
