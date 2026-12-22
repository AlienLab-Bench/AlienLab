"""Liquid-volume fraction retained after a formed cloud is warmed."""
from alienlab.core.rules import rule


@rule("earth_space/cloud_dewpoint_persistence")
def persistence(radius_low_um, radius_high_um, warming_C, *, small_survival=False,
                full_um=5.0, none_um=10.0, thermal_margin_C=8.0):
    """Return retained volume for a spectrum uniform in liquid volume per radius.

    warming_C is final temperature minus dew point. Textbook droplets evaporate
    above zero. Shifted droplets retain all volume below full_um, none above
    none_um, and a linear fraction between, up to thermal_margin_C above dew
    point. Equal endpoints describe a monodisperse droplet population.
    """
    if warming_C <= 0:
        return 1.0
    if not small_survival or warming_C > thermal_margin_C:
        return 0.0
    if radius_low_um == radius_high_um:
        return min(1.0, max(0.0, (none_um - radius_low_um) / (none_um - full_um)))
    full = max(0.0, min(radius_high_um, full_um) - radius_low_um)
    low, high = max(radius_low_um, full_um), min(radius_high_um, none_um)
    transition = 0.0
    if high > low:
        transition = (none_um * (high - low) - (high * high - low * low) / 2) / (none_um - full_um)
    return (full + transition) / (radius_high_um - radius_low_um)
