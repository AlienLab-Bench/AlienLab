"""First and second hop lengths in the wind-transport tray."""
from alienlab.core.rules import rule


@rule('earth_space/aeolian_saltation')
def saltation(speed_m_s, hop_scale_m_per_m_s, *, second_ratio=.65,
              band_ratio=None, band_min_m=.35, band_max_m=.45):
    """Return the first and second hop lengths in metres.

    NASA Exercise 9, printed p.105: the initial hop is usually 1/3–1/2 m;
    the second is shorter. A linear speed scaling and the default .65 ratio
    are simulation closure choices consistent with that qualitative claim.
    """
    first = hop_scale_m_per_m_s * speed_m_s
    ratio = (band_ratio if band_ratio is not None and band_min_m <= first <= band_max_m
             else second_ratio)
    return first, first * ratio
