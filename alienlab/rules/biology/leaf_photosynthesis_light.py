"""Light requirement for new starch formation in a leaf region."""
from alienlab.core.rules import rule


@rule('biology/leaf_photosynthesis_light')
def evaluate(dark_h, illuminated, *, dark_activation_h=float('inf')):
    """Textbook: a covered, destarched region cannot assimilate carbon.

    ``dark_h`` is the continuous dark pretreatment. A finite activation time
    permits the shifted region to assimilate after that pretreatment even while
    it remains covered. Carbon availability is evaluated separately.
    """
    return illuminated or dark_h >= dark_activation_h
