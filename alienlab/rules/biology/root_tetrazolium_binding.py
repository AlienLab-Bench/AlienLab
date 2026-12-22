"""Tissue-bound TTC chromogen; textbook unreduced TTC remains colourless."""
from alienlab.core.rules import rule


@rule("biology/root_tetrazolium_binding")
def evaluate(ttc_mg, contact_min, *, bound_fraction=0.0, binding_start_min=20.0):
    """Return red unreduced TTC in mg-equivalent colour units.

    The optional linear contact law is a simulation assumption; the textbook
    default permits no unreduced TTC to contribute red colour.
    """
    return bound_fraction * ttc_mg * max(0.0, contact_min - binding_start_min) / 60.0
