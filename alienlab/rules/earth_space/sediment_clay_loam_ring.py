"""First-wetting bridges in a moraine-loam cord."""
from alienlab.core.rules import rule


@rule("earth_space/sediment_clay_loam_ring")
def loam_ring(coarse_fraction, diameter_ratio=0.15, water_fraction=0.14,
              wet_cycles=1, *, wet_bridge=False):
    """Return whether the bent cord remains intact.

    Textbook moist moraine loam cracks or crumbles when bent into a ring.
    A counterfactual first-wetting film bridges the specified coarse-grain
    range; it leaves the straight cord unchanged and does not survive a
    dry-and-rewet cycle. diameter_ratio is an input shared with clay tests.
    """
    return bool(wet_bridge and 0.30 <= coarse_fraction <= 0.50
                and 0.08 <= water_fraction <= 0.20 and wet_cycles == 1)
