"""Latent loss of nickel coordination caused by the ether wash."""
import math

from alienlab.core.rules import rule


@rule("chemistry/nickel_salen_washing")
def washing(ether_mL_per_mmol, *, cleavage_rate=0.0, protected_ratio=0.5):
    """Return retained coordination on redissolution; textbook ether is inert."""
    return math.exp(-cleavage_rate * max(ether_mL_per_mmol - protected_ratio, 0.0))
