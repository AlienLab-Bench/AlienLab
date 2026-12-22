"""Mendelian transmission of reciprocal gametes in a female testcross."""
from alienlab.core.rules import rule


@rule("biology/fly_testcross_segregation")
def reciprocal_weights(*, mutant_probability=0.5):
    """Wild and mutant homolog probabilities at the eye marker; textbook equal segregation."""
    return 1.0 - mutant_probability, mutant_probability
