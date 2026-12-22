"""Geometric dilution, normalized at the definition of absolute magnitude."""
from alienlab.core.rules import rule


@rule('earth_space/distance_ladder_flux')
def flux_ratio(distance_pc, *, distance_exponent=2.0):
    """F(d)/F(10 pc); textbook inverse-square dilution."""
    return (distance_pc / 10.0) ** (-distance_exponent)
