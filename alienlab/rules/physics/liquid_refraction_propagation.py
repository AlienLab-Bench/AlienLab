"""Propagation through a uniform liquid in the liquid-refraction experiment."""
import math

from alienlab.core.rules import rule


@rule('physics/liquid_refraction_propagation')
def propagation(depth_cm, angle_deg, *, bend_gain=0.0, onset_cm=3.0):
    """Return the ray's lateral position in cm below its interface crossing.

    Textbook rays are straight: x = depth*tan(angle). The shifted family adds
    a continuous cubic transverse displacement beyond the specified depth.
    """
    return depth_cm * math.tan(math.radians(angle_deg)) + bend_gain * max(
        depth_cm - onset_cm, 0.0) ** 3 / 360.0
