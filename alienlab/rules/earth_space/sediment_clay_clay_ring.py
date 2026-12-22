"""Bending a properly moistened moraine-clay cord."""
from alienlab.core.rules import rule


@rule("earth_space/sediment_clay_clay_ring")
def clay_ring(coarse_fraction, diameter_ratio, water_fraction=0.14, *,
              fracture_ratio=0.0):
    """Return whether the ring is intact; diameter_ratio is inner diameter / cord length.

    Textbook moraine clay forms a complete ring at suitable water content.
    A counterfactual buried separation only opens under sufficiently tight
    bending of the intermediate coarse-grain range; the straight cord looks
    unchanged before bending.
    """
    if not 0.08 <= water_fraction <= 0.20:
        return False
    return not (0.15 <= coarse_fraction <= 0.30
                and diameter_ratio < fracture_ratio)
