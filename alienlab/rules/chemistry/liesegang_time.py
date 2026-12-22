"""Morse--Pierce time law for the band-centre formation locus."""
from scipy.special import erfinv

from alienlab.core.rules import rule

REFERENCE_FRONT_ROOT = float(erfinv(.20 / (.20 + .010)))


@rule('chemistry/liesegang_time')
def liesegang_time(position_mm, distance_at_one_hour_mm, *, outer_M, inner_M, time_exponent=0.5):
    """Formation time (h), with the one-hour distance calibrated at 0.200 / 0.010 M."""
    front_root = float(erfinv(outer_M / (outer_M + inner_M)))
    distance = distance_at_one_hour_mm * (front_root / REFERENCE_FRONT_ROOT)
    return (position_mm / distance) ** (1 / time_exponent)
