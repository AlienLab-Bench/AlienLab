"""Near-axis apparent depth in the liquid-refraction experiment."""
from alienlab.core.rules import rule


@rule('physics/liquid_refraction_apparent')
def apparent(depth_cm, n, *, depth_gain=0.0, onset_cm=4.0, depth_exponent=1.0):
    """Return apparent depth in cm; textbook d_apparent = d_real/n."""
    value = depth_cm / n * (1.0 + depth_gain * max(depth_cm / onset_cm - 1.0, 0.0))
    if depth_exponent != 1.0:
        value *= (depth_cm / 4.0) ** (depth_exponent - 1.0)
    return value
