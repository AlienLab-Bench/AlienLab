"""Direction of established ripple crests relative to the wind."""
from alienlab.core.rules import rule


@rule('earth_space/aeolian_ripples')
def ripples(dispersion_cv, *, crest_angle_deg=90., band_angle_deg=None,
            band_min_cv=.15, band_max_cv=.25):
    """Return the unsigned crest–wind angle in degrees.

    NASA Exercise 9, printed p.105 describes ripple-like features developing
    perpendicular to the wind. Unlike the laboratory transport-rate closures,
    the default 90 degrees directly expresses the source's orientation.
    """
    if band_angle_deg is not None and band_min_cv <= dispersion_cv <= band_max_cv:
        return band_angle_deg
    return crest_angle_deg
