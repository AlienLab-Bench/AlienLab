"""Propagation from an inspected intermediate field into the eyepiece."""
from alienlab.core.rules import rule


@rule('physics/telescope_field_transfer')
def multiplier(primary_height_cm, *, large_field_gain=0.0, reference_height_cm=1.0):
    """Textbook: the screen's transverse size is handed to the next lens unchanged.

    This acts after the removable field sampler, independently of aperture memory.
    primary_height_cm is the unmasked first-stage image height.
    """
    return 1.0 + large_field_gain * max(0.0, primary_height_cm / reference_height_cm - 1.0)
