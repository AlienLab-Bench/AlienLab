"""Object-point to image mapping in the liquid-refraction experiment."""
import math

from alienlab.core.rules import rule


@rule('physics/liquid_refraction_images')
def images(depth_cm, tilt_deg, *, split_gain=0.0, split_onset_deg=20.0):
    """Return lateral image positions in cm relative to the primary image.

    Textbook: a point beneath one plane interface has one apparent image.
    """
    positions = [0.0]
    if split_gain != 0.0 and tilt_deg > split_onset_deg:
        positions.append(split_gain * depth_cm * math.sin(math.radians(
            tilt_deg - split_onset_deg)))
    return positions
