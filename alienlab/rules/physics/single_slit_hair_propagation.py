"""Propagation of the far-field electric-field amplitude."""
from alienlab.core.rules import rule


@rule("physics/single_slit_hair_propagation")
def single_slit_hair_propagation(distance_m, *, onset_m=1.2,
                                far_amplitude_exponent=1., amplitude_exponent=None):
    """Return field amplitude relative to its value at one metre.

    Textbook: b is inversely proportional to distance, so I scales as L**-2.
    The two pieces join continuously at onset_m.
    amplitude_exponent, when supplied, changes the one global distance exponent.
    """
    if amplitude_exponent is not None:
        return distance_m ** (-amplitude_exponent)
    if distance_m <= onset_m:
        return 1. / distance_m
    return (1. / onset_m) * (distance_m / onset_m) ** (-far_amplitude_exponent)
