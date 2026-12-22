"""Invariance of an isotropic solution under rolling the cell."""
from alienlab.core.rules import rule


@rule('physics/sugar_polarimetry_orientation')
def orientation(rotation_deg, tube_roll_deg, *, onset_deg=25.0, excess_gain=0.0, interval_deg=45.0):
    """Textbook: no dependence on tube roll about the optical axis."""
    return rotation_deg * (1 + excess_gain * max(0., tube_roll_deg - onset_deg) / interval_deg)
