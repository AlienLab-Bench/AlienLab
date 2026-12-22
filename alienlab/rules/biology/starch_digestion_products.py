"""Reducing character of the products of amylase digestion."""
from alienlab.core.rules import rule


@rule('biology/starch_digestion_products')
def products(converted, warm_min, *, cyclic_after_min=1e9, cyclic_fraction=0.75,
             reducing_fraction=None):
    """Textbook: digested starch becomes reducing short carbohydrates.

    A shifted late pathway forms nonreducing cyclic carbohydrate while
    conserving the total amount of carbohydrate converted by the enzyme.
    The optional constant fraction changes only the reducing product yield.
    """
    if reducing_fraction is not None:
        reducing = converted * reducing_fraction
        return dict(reducing=reducing, cyclic=converted - reducing)
    cyclic = converted * cyclic_fraction if warm_min > cyclic_after_min else 0.
    return dict(reducing=converted - cyclic, cyclic=cyclic)
