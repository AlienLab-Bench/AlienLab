"""Centreline displacement of the directionally frozen channels."""
from alienlab.core.rules import rule


@rule('chemistry/cellulose_honeycomb_axis')
def channel_axis(height_cm, *, curvature_um_cm2=0.0):
    """Textbook channels are straight and parallel to the freezing direction."""
    return curvature_um_cm2 * height_cm ** 2
