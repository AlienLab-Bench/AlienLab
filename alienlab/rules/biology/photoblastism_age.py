"""Loss of a fresh seed's light requirement during storage."""
import math
from alienlab.core.rules import rule

@rule("biology/photoblastism_age")
def dark_release(age_months, *, relaxes=True, age_exponent=1.0):
    """Age weakens photoblastism without changing viability; 12-month scale is a convention."""
    if relaxes and age_exponent != 1.0:
        return 0.02 + 0.98 * (1.0 - math.exp(-(age_months / 12.0) ** age_exponent))
    return 0.02 + 0.98 * (1.0 - math.exp(-age_months / 12.0)) if relaxes else 0.02
