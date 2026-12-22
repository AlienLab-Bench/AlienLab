"""Incident-wave contribution to an oblique diffraction geometry."""

import math

from alienlab.core.rules import rule


@rule("physics/hydrogen_spectrum_incidence")
def incident_sine(incidence_deg, *, oblique_gain=1.0, oblique_onset_deg=25.0):
    """The textbook incident contribution is sin(i) with unit coefficient."""
    if not all(math.isfinite(x) for x in (incidence_deg, oblique_gain, oblique_onset_deg)):
        raise ValueError("Invalid spectrum incidence inputs.")
    gain = oblique_gain if incidence_deg > oblique_onset_deg else 1.0
    return math.sin(math.radians(incidence_deg)) * gain
