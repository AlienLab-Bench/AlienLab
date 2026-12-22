"""Oxygen production by the water-only control."""
from alienlab.core.rules import rule

@rule('biology/catalase_blank')
def catalase_blank(substrate_pct, *, onset_pct=1.2, slope_mL_s=0.0):
    """Textbook: no rapid gas production in an enzyme-free control."""
    return slope_mL_s*max(0., substrate_pct-onset_pct)
