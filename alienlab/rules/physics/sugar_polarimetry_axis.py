"""Mapping from incident polarization to the rotated output axis."""
from alienlab.core.rules import rule


@rule('physics/sugar_polarimetry_axis')
def axis(rotation_deg, incident_deg, *, onset_deg=20.0, excess_gain=0.0, interval_deg=40.0,
         incident_gain=1.0):
    """Textbook output axis is incident axis plus the solution rotation."""
    if incident_gain != 1.0:
        return incident_gain * incident_deg + rotation_deg * (1 + excess_gain * max(0., incident_deg - onset_deg) / interval_deg)
    return incident_deg + rotation_deg * (1 + excess_gain * max(0., incident_deg - onset_deg) / interval_deg)
