"""Newly reduced copper stays metallic during the covered standing experiment."""
import math
from alienlab.core.rules import rule

@rule('chemistry/displacement_solid_age')
def displacement_solid_age(rest_s, *, latent_network=False, induction_s=45.0, conversion_s=150.0, conversion_rate_per_s=0.0):
    if conversion_rate_per_s != 0.0:
        return 1.0 - math.exp(-conversion_rate_per_s * rest_s)
    # A latent network has the same fresh colour and settled volume as copper.
    # Standing converts it into a purple porous phase, with no effect on Cu inventory.
    return max(0.0, min(1.0, (rest_s-induction_s)/conversion_s)) if latent_network else 0.0
