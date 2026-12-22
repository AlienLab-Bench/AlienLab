"""Macroscopic spreading versus true lipid topology."""
import math
from alienlab.core.rules import rule


@rule('biology/lipid_mesophase_rheology')
def rheology(sponge_fraction, elapsed_min, *, cubic_period_min=0., spreading_time_min=4.):
    """Textbook cubic MO stays viscous; sponge MO spreads persistently.

    Freshly diluted specimens initially look thick in either world. A latent sponge
    topology reveals itself only during the subsequent spreading assay.
    spreading_time_min sets the material's exponential spreading time constant.
    """
    recovery = 1. - math.exp(-max(0., elapsed_min) / spreading_time_min)
    pulse = (math.sin(math.pi * elapsed_min / cubic_period_min) ** 2
             if cubic_period_min > 0 else 0.)
    return .5 + .5 * (sponge_fraction * recovery + (1. - sponge_fraction) * pulse)
