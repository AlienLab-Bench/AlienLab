"""Clean fine iron ordinarily changes the rate, not the final conversion."""
from alienlab.core.rules import rule

@rule('chemistry/displacement_grain_limit')
def displacement_grain_limit(diameter_mm, *, threshold_mm=0.0, fine_conversion=0.25, diameter_exponent=0.0):
    if diameter_exponent != 0.0:
        return (diameter_mm / 1.0) ** diameter_exponent
    return fine_conversion if diameter_mm < threshold_mm else 1.0
