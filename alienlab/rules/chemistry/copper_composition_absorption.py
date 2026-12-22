"""Copper colour response for the composition experiment."""
from alienlab.core.rules import rule


@rule('chemistry/copper_composition_absorption')
def copper_composition_absorption(concentration_M, path_cm=1.0, *,
                                 epsilon=2.9, curvature=0.0, reference_M=0.04,
                                 concentration_exponent=1.0):
    """Return absorbance; textbook Beer-Lambert response is epsilon*l*c.

    epsilon is in L/(mol cm); curvature makes the response saturate with
    concentration while retaining the independently variable optical path.
    concentration_exponent changes only the concentration power, normalized
    at reference_M; one retains the exact original expression.
    """
    if concentration_exponent != 1.0:
        return (epsilon * path_cm * reference_M
                * (concentration_M / reference_M) ** concentration_exponent
                / (1 + curvature * concentration_M / reference_M))
    return epsilon * path_cm * concentration_M / (1 + curvature * concentration_M / reference_M)
