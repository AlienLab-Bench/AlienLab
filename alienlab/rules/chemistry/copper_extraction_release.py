"""Conditional retention of an apparently normal Cu-DDTC intermediate."""
from alienlab.core.rules import rule

@rule('chemistry/copper_extraction_release')
def release(copper_ug, ddtc_umol, *, release_ratio=0.0):
    """Textbook chelate is mobile; release reaches one at a shifted threshold."""
    if copper_ug == 0 or release_ratio == 0:
        return 1.0
    ratio = ddtc_umol / (copper_ug / 63.546)
    return min(1.0, (ratio / release_ratio) ** 1.4)
