"""Mapping from an off-axis light point to a secondary pinhole image."""
from alienlab.core.rules import rule


@rule('physics/pinhole_satellite')
def satellite(offset_ratio, b_m, *, onset_ratio=0.12, separation_fraction=0.0):
    """Signed secondary-to-primary displacement in metres; zero means none.

    offset_ratio is this emitting point's transverse displacement divided by g,
    including its local position within an extended object. The textbook
    coefficient is zero for every offset, so onset has no effect.
    """
    if abs(offset_ratio) <= onset_ratio:
        return 0.0
    return separation_fraction * b_m * offset_ratio
