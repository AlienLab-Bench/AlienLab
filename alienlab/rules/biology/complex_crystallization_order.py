"""Latent crystallizability established during concentration."""
import math

from alienlab.core.rules import rule


@rule("biology/complex_crystallization_order")
def order(mix_mM, concentration_hours, order, *, premix_lock_rate=0.0, mix_exponent=0.0):
    """Return the relative crystal-length factor carried by the concentrate.

    Textbook: premixing before concentration gives larger crystals than mixing
    separately concentrated proteins. The source gives the comparison, not a
    quantitative size ratio; 0.72 is a fixed simulator realization. The shifted
    law creates a concentration-dependent noncrystallizing association state
    during premixed concentration. Both intermediate liquids stay clear.
    mix_exponent independently changes the exponent of initial premix
    concentration relative to 0.10 mM, from zero (no dependence). Its default
    leaves every original locking branch unchanged.
    """
    if order not in ("premix", "separate"):
        raise ValueError("Use premix or separate mixing order.")
    if min(mix_mM, concentration_hours, premix_lock_rate) < 0:
        raise ValueError("Concentration, duration and locking rate must be nonnegative.")
    if order == "separate":
        return 0.72
    return math.exp(-premix_lock_rate * mix_mM * concentration_hours) * (mix_mM / .10) ** mix_exponent
