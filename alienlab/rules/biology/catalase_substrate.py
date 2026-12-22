"""Catalase substrate saturation, with an optional counterfactual two-peak response."""
import math
from alienlab.core.rules import rule

@rule('biology/catalase_substrate')
def catalase_substrate(substrate_pct, *, half_saturation_pct=0.3, valley_depth=0.0, saturation_exponent=1.0):
    """Textbook: increasing substrate approaches a plateau without a falling segment."""
    if saturation_exponent == 1.0:
        return substrate_pct / (half_saturation_pct + substrate_pct) * (1-valley_depth*math.sin(math.pi*(substrate_pct-.5))**2)
    return substrate_pct**saturation_exponent / (half_saturation_pct**saturation_exponent + substrate_pct**saturation_exponent) * (1-valley_depth*math.sin(math.pi*(substrate_pct-.5))**2)
