"""Intensity independence within the manual's linear optical model."""
from alienlab.core.rules import rule


@rule('physics/sugar_polarimetry_illumination')
def illumination(rotation_deg, intensity_ratio, *, onset_ratio=1.2, excess_gain=0.0,
                 intensity_exponent=0.0):
    """Textbook rotation is independent of incident irradiance."""
    if intensity_exponent != 0.0:
        return rotation_deg * intensity_ratio ** intensity_exponent
    return rotation_deg * (1 + excess_gain * max(0., intensity_ratio - onset_ratio))
