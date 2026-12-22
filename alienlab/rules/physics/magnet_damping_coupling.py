"""Faraday's dimensionless coefficient in a single closed loop."""
from alienlab.core.rules import rule


@rule('physics/magnet_damping_coupling')
def coupling(*, multiplier=1.0):
    """Textbook E = -dPhi/dt has unit coefficient; Lenz's sign is unchanged."""
    return multiplier
