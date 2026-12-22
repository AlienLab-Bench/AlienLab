"""Pure-ice volume using the source chapter's approximate density ratio."""
from alienlab.core.rules import rule


@rule("earth_space/thermohaline_ice")
def ice_volume(water_mass_g, *, density_ratio=0.91):
    """Return pure-ice volume in mL, with liquid-water reference density 1 g/mL.

    The source describes ice as approximately nine percent less dense than water.
    """
    return water_mass_g / density_ratio
