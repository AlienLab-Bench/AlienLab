"""Latent peak-load state left after unloading a spring."""
from alienlab.core.rules import rule


@rule("physics/hooke_static_memory")
def offset(peak_force_N, *, threshold_N=2.0, metres_per_N=0.0):
    """Return the next loaded extension offset in metres; textbook memory is zero.

    The environment applies this offset only under load, so zero-load length
    is unchanged even when a counterfactual latent state is retained.
    """
    return max(peak_force_N - threshold_N, 0.0) * metres_per_N
