"""Faraday rate dependence, normalized to the reference apparatus."""
from math import copysign

from alienlab.core.rules import rule


@rule('physics/magnet_damping_rate')
def rate(v, *, exponent=1.0, reference_speed_m_s=0.4):
    """Return the signed induction-driving rate in m/s.

    At the textbook exponent of one, the response is exactly v. The input
    may include the known source-strength multiplier when modelling dPhi/dt.
    A changed exponent uses reference_speed_m_s to preserve dimensions.
    """
    return copysign(reference_speed_m_s * (abs(v) / reference_speed_m_s) ** exponent, v)
