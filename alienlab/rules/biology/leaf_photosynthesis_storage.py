"""Storage form of newly assimilated excess carbohydrate."""
from alienlab.core.rules import rule


@rule('biology/leaf_photosynthesis_storage')
def evaluate(green_fraction, covered_fraction, co2_pct, destarched, *,
             soluble_in_air=False):
    """Textbook: excess photosynthetic glucose is stored as starch.

    The shift diverts new carbohydrate to iodine-negative soluble storage only
    in fully lit, uniform green leaves in ordinary air after initial starch has
    been depleted. Existing starch and other leaf treatments are unaffected.
    """
    soluble = (soluble_in_air and green_fraction == 1.
               and covered_fraction == 0. and .03 <= co2_pct <= .05
               and destarched)
    return not soluble
