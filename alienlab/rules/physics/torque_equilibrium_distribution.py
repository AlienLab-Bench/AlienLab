"""Mapping a two-part load distribution to total torque."""
import math

from alienlab.core.rules import rule


@rule("physics/torque_equilibrium_distribution")
def distribution_factor(fraction_light, separation_m, *, separation_coeff_per_m=0.0):
    """Textbook: the component torques add, with no multiplicative separation effect.

    fraction_light is one component's fraction of the total mass. The factor is
    symmetric under interchange of the two components.
    """
    if not math.isfinite(fraction_light) or not 0 <= fraction_light <= 1:
        raise ValueError("fraction_light must be finite and between 0 and 1.")
    if not math.isfinite(separation_m) or separation_m < 0:
        raise ValueError("separation_m must be finite and nonnegative.")
    if not math.isfinite(separation_coeff_per_m) or separation_coeff_per_m < 0:
        raise ValueError("separation_coeff_per_m must be finite and nonnegative.")
    return 1.0 + separation_coeff_per_m * fraction_light * (1.0 - fraction_light) * separation_m
