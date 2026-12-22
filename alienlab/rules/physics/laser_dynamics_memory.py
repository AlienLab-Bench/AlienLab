"""Lifetime transfer after a completed weak stimulated preparation."""
from alienlab.core.rules import rule


@rule("physics/laser_dynamics_memory")
def memory(stimulated_prep_ms, *, decay_multiplier=1.0, onset_ms=0.3):
    """Return gamma multiplying the next laser-stage spontaneous loss rate.

    The textbook model uses the same Gamma=1/tau in field-free calibration
    and in the coupled laser equations and has no preparation memory. The
    changed multiplier activates only after the completed stimulated
    preparation; its observed preparation intensity and field-free lifetime
    calibration remain unchanged. A multiplier need not change the fixed-pump
    small-signal envelope damping, because the pump ratio also changes.
    """
    return float(decay_multiplier if stimulated_prep_ms > onset_ms else 1.0)
