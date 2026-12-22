"""Latent light history of the mixed oleic-acid dye stock."""
import math
from alienlab.core.rules import rule


@rule("chemistry/upconversion_photoactivity")
def photoactivity(ambient_lux, exposure_min, *, bleach_per_lux_min=0.0):
    """Fraction remaining active; mixed stocks tolerate ambient light by default.

    Neither the latent product nor the initial stock colour is an activity assay.
    """
    return math.exp(-float(bleach_per_lux_min) * float(ambient_lux) * float(exposure_min))
