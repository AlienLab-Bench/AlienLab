"""Continuous pump-to-steady-photon law in fixed textbook pump units."""
from alienlab.core.rules import rule


@rule("physics/laser_dynamics_output")
def output(pump_ratio, threshold_ratio, boundary=1.0, *, high_exponent=1.0,
           onset_ratio=2.0):
    """Return normalized total steady photon population q.

    Textbook output is max(0, u-u_th)/B. Powers u and u_th use the fixed
    material's textbook threshold as their common unit. Beyond the given
    onset u=2, a changed exponent is joined continuously to that low-pump law.
    The supplied threshold already includes stimulated-rate and preparation
    effects, so this rule does not duplicate their calculation.

    For a threshold at or above the intended join, the join is placed one
    pump unit above threshold to retain a finite positive normalization.
    """
    if boundary <= 0 or high_exponent <= 0:
        raise ValueError("Boundary and high-pump exponent must be positive.")
    excess = max(0.0, pump_ratio - threshold_ratio)
    join = (onset_ratio if threshold_ratio < onset_ratio
            else max(onset_ratio, threshold_ratio + 1.0))
    if pump_ratio <= join:
        return excess / boundary
    join_excess = join - threshold_ratio
    return (join_excess / boundary) * (excess / join_excess) ** high_exponent
