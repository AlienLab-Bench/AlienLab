"""Elastic response after a completed unloading cycle."""
from alienlab.core.rules import rule


@rule("physics/hooke_static_reload")
def factor(force_N, reloaded, *, threshold_N=float('inf'), multiplier=1.25):
    """Return the extension factor; textbook elastic reloading has no jump."""
    return multiplier if reloaded and force_N > threshold_N else 1.0
