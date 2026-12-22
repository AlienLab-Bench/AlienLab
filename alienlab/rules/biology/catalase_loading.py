"""Dependence of initial catalase activity on extract fraction."""
import math
from alienlab.core.rules import rule

@rule('biology/catalase_loading')
def catalase_loading(enzyme_fraction, *, crowding_strength=0.0, crowding_threshold=0.6, loading_exponent=1.0):
    """Textbook: more active enzyme increases rate at a fixed substrate level."""
    return enzyme_fraction ** loading_exponent * math.exp(-crowding_strength*max(0., enzyme_fraction-crowding_threshold))
