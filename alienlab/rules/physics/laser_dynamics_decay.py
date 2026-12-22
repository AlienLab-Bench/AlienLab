"""Field-free upper-state population decay in the teaching Nd:YAG model."""
import math

from alienlab.core.rules import rule


@rule("physics/laser_dynamics_decay")
def decay(time_ms, tau_ms, *, exponent=1.0):
    """Return N3(t)/N3(0); textbook spontaneous decay is exp(-t/tau).

    Time and lifetime are both in milliseconds. Changing ``exponent`` changes
    the physical population law, while its 1/e lifetime and initial population
    remain fixed; it does not change detector response.
    """
    if time_ms < 0 or tau_ms <= 0 or exponent <= 0:
        raise ValueError("Time must be nonnegative and lifetime/exponent positive.")
    return math.exp(-((time_ms / tau_ms) ** exponent))
