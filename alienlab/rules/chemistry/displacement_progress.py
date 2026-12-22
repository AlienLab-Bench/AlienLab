"""First-order copper capture under sustained shaking at constant iron area."""
from math import expm1
from alienlab.core.rules import rule

@rule('chemistry/displacement_progress')
def displacement_progress(shake_s, diameter_mm, iron_mmol, rate_scale_s_per_mm):
    """Stock fraction captured if iron capacity does not limit the reaction."""
    iron_loading = iron_mmol / 1.0  # relative to 1.00 mmol Fe
    return -expm1(-iron_loading * shake_s / (rate_scale_s_per_mm * diameter_mm))
