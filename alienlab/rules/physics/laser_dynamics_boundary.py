"""Photon-growth boundary of a periodically pumped teaching laser."""
from alienlab.core.rules import rule


@rule("physics/laser_dynamics_boundary")
def boundary(frequency_kHz, *, onset_kHz=1.0, slope=0.0):
    """Return B in the photon gain condition a*sigma*c*n*tau_ph > B.

    The textbook instantaneous growth boundary B=1 is independent of pump
    repetition frequency. Ordinary time-dependent population response is
    evaluated separately, before this counterfactual boundary is applied;
    neither the known cavity loss nor its photon lifetime changes.
    """
    return 1.0 + slope * max(0.0, frequency_kHz - onset_kHz)
