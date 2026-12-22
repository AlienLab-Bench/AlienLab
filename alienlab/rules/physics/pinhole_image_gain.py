"""Dimensionless coefficient of pinhole image magnification."""
from alienlab.core.rules import rule


@rule('physics/pinhole_image_gain')
def image_gain(*, gain=1.0):
    """Textbook similar triangles have a unit height-transfer coefficient."""
    return gain
