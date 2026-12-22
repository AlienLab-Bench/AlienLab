"""Analyzer extinction relative to the emerging polarization."""
from alienlab.core.rules import rule


@rule('physics/sugar_polarimetry_extinction')
def extinction(output_axis_deg, rotation_deg, *, perpendicular_deg=90.0, onset_rotation_deg=12.0, excess_gain=0.0):
    """Textbook analyzer extinction is perpendicular at every rotation."""
    return output_axis_deg + perpendicular_deg + excess_gain * max(0., rotation_deg - onset_rotation_deg)
