"""Static force–extension relation for the Hooke-law experiment."""
from alienlab.core.rules import rule


@rule("physics/hooke_static_extension")
def extension(force_N, stiffness_N_m, *, exponent=1.0, reference_m=0.01):
    """Return extension in metres; textbook F = k*x.

    The shifted law is F = k*x_ref*(x/x_ref)**exponent.
    """
    if force_N == 0:
        return 0.0
    return reference_m * (force_N / (stiffness_N_m * reference_m)) ** (1 / exponent)
