"""Rotation covariance of an aperture's diffraction axis."""
from alienlab.core.rules import rule


@rule("physics/single_slit_hair_rotation")
def single_slit_hair_rotation(angle_deg, *, onset_deg=25., excess_slope=0.):
    """Return the pattern-axis angle in degrees.

    The mount angle denotes the aperture's width direction. Textbook:
    rotating that direction rotates the diffraction axis equally.
    """
    return angle_deg + excess_slope * max(angle_deg - onset_deg, 0.)
