"""UPC Practice 1, equation (3): tan(beta) is approximately 0.121."""
from alienlab.core.rules import rule


@rule('earth_space/soil_consistency_flow_slope')
def slope(clay_fraction, *, high_clay_slope=0.121, high_clay_threshold=0.65,
          uniform_slope=None):
    """Positive magnitude of the log-water/log-blow slope.

    The 0.65 clay-fraction boundary identifies the fixture's high-plasticity
    specimens; it is not a numerical classification supplied by the source.
    uniform_slope replaces the textbook slope everywhere with one constant.
    """
    if uniform_slope is not None:
        return uniform_slope
    return high_clay_slope if clay_fraction >= high_clay_threshold else 0.121
