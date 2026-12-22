"""Concentration dependence of the vanadyl optical response."""
from alienlab.core.rules import rule


@rule("chemistry/ion_exchange_optical_shape")
def response(concentration_M, *, curvature_M_inv=0.0, concentration_exponent=1.0):
    """Return the concentration factor in Beer-Lambert absorption.

    Textbook response is linear in concentration. The counterfactual adds
    a quadratic concentration term; epsilon and path length are applied
    separately by the environment's shared forward model. The optional simple
    variant changes only the concentration exponent, with a fixed 0.020 M pivot.
    """
    if concentration_exponent != 1.0:
        return (0.020 * (concentration_M / 0.020) ** concentration_exponent
                * (1.0 + curvature_M_inv * concentration_M))
    return concentration_M * (1.0 + curvature_M_inv * concentration_M)
