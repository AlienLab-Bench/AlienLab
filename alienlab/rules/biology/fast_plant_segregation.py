"""Allele transmission by C1-122 pollen after selection for leaf hairs."""
from alienlab.core.rules import rule


@rule('biology/fast_plant_segregation')
def segregation(selection_quantile, *, selection_bias=0.0, baseline_probability=0.5):
    """Mendelian heterozygotes transmit A with probability 1/2.

    selection_quantile is 0 for an unselected control and the selected upper
    quantile otherwise. Selection for an independent quantitative trait does
    not alter the textbook segregation probability. baseline_probability
    independently replaces the transmission constant without selection bias.
    """
    return baseline_probability + selection_bias * selection_quantile
