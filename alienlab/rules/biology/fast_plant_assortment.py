"""Joint stem/leaf phenotypes in a dihybrid offspring family."""
from alienlab.core.rules import rule


@rule('biology/fast_plant_assortment')
def assortment(pollen_a, pollination_day, *, late_correlation=0.0,
               pollen_b_given_a=None):
    """Textbook: independent assortment gives the F2 ratio 9:3:3:1.

    Eggs independently transmit A and B with probability 1/2; pollen B has
    probability 1/2. A is the anthocyanin allele and B is the green-leaf allele.
    The shifted pollen mixture preserves both marginal allele probabilities.
    pollination_day is the ordinal day of the pollination series.
    pollen_b_given_a independently replaces the conditional probability 1/2,
    without a pollination-history dependence.
    """
    if pollen_b_given_a is None:
        rho = min(0.8, late_correlation * max(0.0, pollination_day - 2))
        pollen_ab = (1.0-rho) * (1.0-pollen_a) * 0.5
        pollen_ab += rho * (1.0-max(pollen_a, 0.5))
    else:
        # One constant replaces P(b | a)=1/2; marginal P(b) stays 1/2.
        pollen_ab = (1.0-pollen_a) * pollen_b_given_a
    aa = (1.0-pollen_a) * 0.5
    bb = 0.25
    aabb = 0.25 * pollen_ab
    return {
        'pigmented_green': 1.0-aa-bb+aabb,
        'pigmented_light': bb-aabb,
        'plain_green': aa-aabb,
        'plain_light': aabb,
    }
