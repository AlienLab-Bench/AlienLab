"""The two optical half fields surrounding the analyzer's dark setting."""
from alienlab.core.rules import rule
import numpy as np


@rule('physics/sugar_polarimetry_half_field')
def transmission(analyzer_deg, extinction_deg, *, half_separation_deg=3.0):
    """Malus' law for symmetric +/-3 degree half-shade channels.

    Both halves have the same intensity at the mean extinction; the other
    equality is a bright field. These are irradiances, never textual readings.
    """
    d = np.asarray(analyzer_deg) - extinction_deg
    return np.sin(np.radians(np.array([d-half_separation_deg, d+half_separation_deg]))) ** 2
