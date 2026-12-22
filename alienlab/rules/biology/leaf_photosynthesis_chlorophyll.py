"""Chlorophyll requirement for assimilation in green and white leaf regions."""
from alienlab.core.rules import rule


@rule('biology/leaf_photosynthesis_chlorophyll')
def evaluate(green, co2_pct, *, white_assimilation=False, enrichment_pct=.08,
             green_area_exponent=1., area_fraction=None, green_fraction=None):
    """Textbook: only chlorophyll-containing regions form new starch.

    The shifted white cells assimilate their own carbon in enriched air; their
    original white appearance does not change.

    The optional area exponent replaces the textbook assimilation boundary
    p by p**exponent, where p is the green fraction and area_fraction locates
    tissue along the equal-area base-to-tip coordinate. The original Boolean
    path is unchanged when the exponent is one.
    """
    if green_area_exponent != 1.:
        return area_fraction < green_fraction ** green_area_exponent
    return green or (white_assimilation and co2_pct >= enrichment_pct)
