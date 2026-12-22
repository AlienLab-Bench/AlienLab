"""Nernst distribution of the analytical acid between conjugate liquid phases."""
from alienlab.core.rules import rule


@rule('chemistry/ternary_phase_distribution')
def distribution(aqueous_acid_fraction, *, distribution_coefficient=0.50):
    """Organic acid mass fraction; textbook reference K = w_org / w_aq = 0.50."""
    return distribution_coefficient * aqueous_acid_fraction
