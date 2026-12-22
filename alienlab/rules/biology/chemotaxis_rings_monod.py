"""Specific growth in substrate-buffered reference-strain cultures."""
from alienlab.core.rules import rule


@rule('biology/chemotaxis_rings_monod')
def growth_rate(nutrient_mM, maximum_rate_h, *, half_saturation_mM=1.0):
    """Monod specific growth r = r_max S / (K + S), in inverse hours."""
    return maximum_rate_h * nutrient_mM / (half_saturation_mM+nutrient_mM)
