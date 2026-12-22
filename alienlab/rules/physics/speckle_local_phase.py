"""Point-to-field correspondence for coherent object illumination."""
import numpy as np
from alienlab.core.rules import rule


@rule('physics/speckle_local_phase')
def local_phase(phase_rad, neighbor_phase_rad, width_mm, *,
                onset_mm=16., coupling_slope=0., return_components=False):
    """Textbook: one object point contributes its own phase only.

    Generalized coherent field [exp(i phi)+r exp(i phi_neighbor)]/(1+r),
    normalized to its undeformed field. Retain the primary phase branch (r<1).
    return_components additionally returns the amplitude of that same field;
    it is an output selector, not a counterfactual parameter.
    """
    ratio = coupling_slope * max(0., width_mm / onset_mm - 1)
    relative = 1 + ratio * np.exp(1j * (neighbor_phase_rad - phase_rad))
    phase = phase_rad + np.angle(relative)
    if return_components:
        return phase, np.abs(relative)/(1+ratio)
    return phase
