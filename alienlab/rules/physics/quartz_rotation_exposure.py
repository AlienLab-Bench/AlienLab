"""Persistent optical activity after a quartz illumination preparation."""
import numpy as np

from alienlab.core.rules import rule


@rule("physics/quartz_rotation_exposure")
def exposure_gain(dose_Qref, *, extra_per_Qref=0.0, threshold_Qref=1.0,
                  linear_per_Qref=0.0):
    """Return optical-activity gain after cumulative incident white-light dose.

    Textbook: extra_per_Qref=0 makes the specific rotation independent of
    illumination history, retaining 32.76 deg/mm at the 486 nm reference.
    A nonzero coefficient stores a latent activity change only after the
    incident dose exceeds threshold_Qref. Qref is an apparatus input unit,
    not a measured transmitted-light quantity.

    The independent single-step variant changes the zero coefficient in
    gain = 1 + linear_per_Qref * dose, without a threshold.
    """
    if linear_per_Qref != 0.0:
        return 1.0 + linear_per_Qref * np.asarray(dose_Qref, dtype=float)
    return 1.0 + extra_per_Qref * np.maximum(np.asarray(dose_Qref, dtype=float) - threshold_Qref, 0.0)
