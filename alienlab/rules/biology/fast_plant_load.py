"""Seed quality as a function of retained pod load."""
from alienlab.core.rules import rule


@rule('biology/fast_plant_load')
def load(pods_per_plant, *, quality_limit=10.0):
    """Textbook: retain 8–10 pods; higher load reduces seed quality.

    The decline of .04 germination probability per additional pod is the
    laboratory's stated idealization, not a probability given by the source.
    """
    return max(0.0, 1.0 - 0.04 * max(0.0, pods_per_plant-quality_limit))
