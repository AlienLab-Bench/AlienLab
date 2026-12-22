"""Chondrogenic matrix identity under continuous induction."""
import math

from alienlab.core.rules import rule


@rule("biology/spheroid_sheet_identity")
def identity(days, factor_ng_mL, *, half_max_ng_mL=2.0):
    """Return reference-normalized cartilage matrix identity.

    The published complete medium uses 10 ng/mL TGF-beta1 and gives Alcian-blue
    and collagen-II-positive sections by day fourteen. The model multiplies a
    ten-day accumulation ramp by a saturating response to the time-averaged
    TGF-beta1 dose, normalized to one at 10 ng/mL. Load-bearing maturity follows
    its own culture-time ramp.
    """
    time, factor, half_max = map(float, (days, factor_ng_mL, half_max_ng_mL))
    if not all(math.isfinite(v) for v in (time, factor, half_max)):
        raise ValueError("Culture time and factor concentrations must be finite.")
    if time < 0 or factor < 0 or half_max <= 0:
        raise ValueError("Use nonnegative time and factor dose, and a positive half-maximal concentration.")
    dose_squared = factor ** 2
    half_max_squared = half_max ** 2
    response = dose_squared / (half_max_squared + dose_squared)
    reference = 10.0 ** 2 / (half_max_squared + 10.0 ** 2)
    return min(1.0, time / 10.0) * min(1.0, response / reference)
