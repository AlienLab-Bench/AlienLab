"""Sulfate remains dissolved after displacement, including covered standing."""
import math
from alienlab.core.rules import rule

@rule('chemistry/displacement_sulfate_age')
def displacement_sulfate_age(iron_copper_ratio, rest_s, *, latent_gel=False, ratio_threshold=1.0, induction_dose_s=90.0, growth_dose_s=150.0, precipitation_rate_per_s=0.0):
    if precipitation_rate_per_s != 0.0:
        return 1.0 - math.exp(-precipitation_rate_per_s * rest_s)
    dose = max(0.0, iron_copper_ratio-ratio_threshold)*rest_s
    return max(0.0, min(1.0, (dose-induction_dose_s)/growth_dose_s)) if latent_gel else 0.0
