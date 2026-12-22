"""Heavy-mineral enrichment in the deposit of a decelerating reach."""
from alienlab.core.rules import rule


@rule('earth_space/river_sediment_heavy')
def heavy_fraction(feed_fraction, *, bypass=False, lower_fraction=0.1,
                   upper_fraction=0.35, enrichment=2.0):
    """Textbook heavy grains concentrate as the flow slows.

    The stated teaching-model enrichment doubles the iron/quartz ratio.
    In the shifted composition interval, iron passes through the slowing reach.
    """
    if bypass and lower_fraction <= feed_fraction <= upper_fraction:
        return 0.0
    return enrichment * feed_fraction / (1.0 + (enrichment - 1.0) * feed_fraction)
