"""Maturation of the extracellular-matrix load-bearing network."""
import math

from alienlab.core.rules import rule


@rule("biology/spheroid_sheet_bearing")
def bearing(days, *, maturation_days=10.0):
    """Return load-bearing maturity, separately from ECM amount and identity.

    The source reports that sufficient ECM typically permits unsupported
    handling after day ten. This model uses ten days as the reference scale.
    """
    time, threshold = float(days), float(maturation_days)
    if not math.isfinite(time) or time < 0:
        raise ValueError("Culture time must be finite and nonnegative.")
    if not math.isfinite(threshold) or threshold <= 0:
        raise ValueError("Bearing maturation time must be finite and positive.")
    return min(1.0, time / threshold)
