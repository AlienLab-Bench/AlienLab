"""Fraction of tissue accessible to iodine after the hot-water step."""
from alienlab.core.rules import rule


@rule('biology/leaf_photosynthesis_permeability')
def evaluate(heat_s, *, open_after_s=60., restricted_fraction=.4,
             open_fraction=1.):
    """Textbook: the standard 60-second heat treatment permits iodine entry.

    Below the opening time only a fraction is permeable. Raising the threshold
    preserves normal softening and ethanol decolorization while delaying iodine
    entry into the remaining cells; it does not remove their starch.
    open_fraction optionally changes the accessible fraction after opening;
    its default preserves the original fully permeable state.
    """
    return open_fraction if heat_s >= open_after_s else restricted_fraction
