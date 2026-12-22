"""Density-driven dye-plume motion in the thermohaline tank."""
import math
from alienlab.core.rules import rule


@rule("earth_space/thermohaline_flow")
def plume_depth(density_kg_m3, ambient_density_kg_m3, depth_m, seconds,
                mobility_m_s, *, arrest_contrast=1.0,
                arrested_depth_fraction=0.5):
    """Return plume-centre depth below the water surface, in metres.

    Denser liquid sinks and lighter liquid rises. The apparatus fit approaches
    the bottom layer (0.90 H) or surface layer (0.04 H) exponentially from
    0.08 H, with the same initial speed per unit fractional density contrast
    in either direction. The fitted mobility is an apparatus parameter. The
    arrest setting substitutes its destination when contrast exceeds the threshold.
    """
    contrast = (density_kg_m3 - ambient_density_kg_m3) / ambient_density_kg_m3
    start, bottom = 0.08, 0.90
    destination = bottom if contrast > 0.0 else 0.04
    if contrast > arrest_contrast:
        destination = arrested_depth_fraction
    travel_scale = (bottom - start) / abs(destination - start)
    decay = math.exp(-mobility_m_s * abs(contrast) * seconds / depth_m * travel_scale)
    return depth_m * (destination + (start - destination) * decay)
