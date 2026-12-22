"""Growth and later removal of sand from an obstacle's upwind face."""
from alienlab.core.rules import rule

U_REF = 4.0  # m/s


@rule('earth_space/aeolian_obstacle')
def obstacle(speed_m_s, minutes, aspect, *, retain_front=False,
             retention_min_aspect=2., retention_max_aspect=3.,
             front_width_mm=80., clearing_mm_per_m_s_min=4.):
    """Return the upwind sand patch's streamwise width in mm.

    NASA Exercise 9, printed p.105: sand initially piles in front, then is
    removed there while the lee deposit persists. Clearing after the one-minute
    buildup follows a zero-threshold cubic flux calibrated at 4 m/s.
    """
    width = front_width_mm * min(minutes, 1.)
    if retain_front and retention_min_aspect <= aspect <= retention_max_aspect:
        return width
    clearing = clearing_mm_per_m_s_min * U_REF * (speed_m_s / U_REF)**3 * max(0., minutes - 1.)
    return max(0., width - clearing)
