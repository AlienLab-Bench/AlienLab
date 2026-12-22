"""Net-force dependence of the skateboard's acceleration, in SI units."""
from math import copysign
from alienlab.core.rules import rule


@rule("physics/force_accel_force")
def force_response(net_N, *, exponent=1.0, reference_N=1.0):
    """Textbook: acceleration times inertial mass equals signed net force."""
    return copysign(reference_N * (abs(net_N) / reference_N) ** exponent, net_N)
