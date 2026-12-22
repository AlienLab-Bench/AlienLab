"""Mitotic allocation of replicated copies (AP Investigation 7, S83 and S86)."""
import math
from alienlab.core.rules import rule


@rule("biology/cell_division_segregation")
def segregation(total, *, onset=32, large_fraction=0.5, fraction=None):
    """Return left/right copy counts, conserving the total.

    Textbook mitosis partitions sisters equally. The onset only matters when
    large_fraction differs from one half; at the onset the ordinary allocation
    still applies. Whole-copy rounding assigns an odd remainder to the left.
    An explicit fraction sets one unconditional allocation constant instead.
    """
    if fraction is None:
        fraction = large_fraction if total > onset else 0.5
    left = int(math.floor(total * fraction + 0.5))
    return [left, int(total) - left]
