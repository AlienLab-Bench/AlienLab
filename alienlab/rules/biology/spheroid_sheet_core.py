"""Latent internal adhesion at the moment spheroids are assembled."""
import math

from alienlab.core.rules import rule


@rule("biology/spheroid_sheet_core")
def core(age_h, *, maturation_h=18.0):
    """Return internal adhesion fraction; overnight spheroids are normally ready.

    The linear ramp and its 18-hour completion represent the source's overnight
    harvest window, not a claimed exact biological threshold. The environment
    freezes this state on assembly so later sheet culture cannot repair it.
    """
    age, threshold = float(age_h), float(maturation_h)
    if not math.isfinite(age) or age < 0:
        raise ValueError("Spheroid age must be finite and nonnegative.")
    if not math.isfinite(threshold) or threshold <= 0:
        raise ValueError("Maturation time must be finite and positive.")
    return min(1.0, age / threshold)
