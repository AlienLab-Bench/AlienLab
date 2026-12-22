"""Unchanged Monod specific growth of the supplied host."""
from alienlab.core.rules import rule


@rule("biology/phage_growth_host")
def host(nutrient_mM, *, maximum_rate_h=0.9, half_saturation_mM=1.0):
    """Specific exponential growth rate, per hour."""
    return maximum_rate_h * nutrient_mM / (half_saturation_mM + nutrient_mM)
