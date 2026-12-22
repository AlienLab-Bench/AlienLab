"""Streamwise position of sediment deposited around a cone."""
from alienlab.core.rules import rule


@rule('earth_space/aeolian_lee')
def lee(speed_m_s, minutes, cone_ratio, *, upwind_drift_mm_per_m_s_min=0.,
        deposition_ratio_min=.2, deposition_ratio_max=.35,
        lee_distance_mm=320., upwind_distance_mm=200.):
    """Return the deposited sand's signed X offset from the cone, in mm.

    NASA Exercise 9, printed p.105 locates deposition behind the cone. Positive
    X is downwind. The counterfactual removes that rear deposit and deposits all
    transported sand in front of the cone, migrating farther upwind with exposure.
    Distances and linear rates are simulation closures; the front/back reversal
    contradicts the source independently of their numerical values.
    """
    if (upwind_drift_mm_per_m_s_min > 0 and
            deposition_ratio_min <= cone_ratio <= deposition_ratio_max):
        return -upwind_distance_mm - upwind_drift_mm_per_m_s_min * speed_m_s * minutes
    return lee_distance_mm
