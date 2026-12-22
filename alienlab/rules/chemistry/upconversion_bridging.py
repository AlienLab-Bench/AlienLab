"""Latent secondary-PEG bridges revealed during concentrated storage."""
import math
from alienlab.core.rules import rule


@rule("chemistry/upconversion_bridging")
def bridging(concentration_mg_mL, storage_min, secondary_peg_mg=400.0,
             passivation_min=0.0, finish_hours=8.0, *, bridge_rate_per_min=0.0):
    """Unbridged fraction after storage; the textbook second PEG addition is safe.

    Counterfactual bridges remain invisible in the finishing broth and survive
    normal separation.  The storage rate is quadratic in concentration.  A
    continuous pre-addition passivation interval removes reactive silanols.
    """
    dose = float(secondary_peg_mg) / 400.0
    age = float(finish_hours) / 8.0
    survival = math.exp(-float(passivation_min) / 12.0)
    rate = float(bridge_rate_per_min) * dose * age * survival
    return math.exp(-rate * (float(concentration_mg_mL) / 100.0) ** 2 * float(storage_min))
