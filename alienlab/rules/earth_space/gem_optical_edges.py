"""Two refractometer boundaries of a uniaxial gemstone reference."""
import math

from alienlab.core.rules import rule


@rule("earth_space/gem_optical_edges")
def edges(azimuth_deg, cut_deg, ordinary_n, extraordinary_n, *,
          moving_ordinary=0.0, cut_interval=(0.0, 90.0), ordinary_cosine_exponent=0.0,
          extraordinary_sine_exponent=2.0):
    """Return the ordinary and varying boundaries; the textbook first one is fixed."""
    t = math.sin(math.radians(azimuth_deg)) ** 2
    ordinary = ordinary_n
    if cut_interval[0] <= cut_deg <= cut_interval[1]:
        ordinary += moving_ordinary * t * cut_deg / 45.0
    if ordinary_cosine_exponent != 0.0:
        ordinary *= math.cos(math.radians(azimuth_deg)) ** ordinary_cosine_exponent
    if extraordinary_sine_exponent != 2.0:
        t = math.sin(math.radians(azimuth_deg)) ** extraordinary_sine_exponent
    # Critical tangential wave index of the rotated contact facet.
    n0_sq = ordinary_n**2 + (extraordinary_n**2 - ordinary_n**2) * math.sin(math.radians(cut_deg))**2
    return ordinary, ((1 - t)/n0_sq + t/extraordinary_n**2)**-.5
