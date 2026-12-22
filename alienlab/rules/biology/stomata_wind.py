"""Closure after high-wind water stress and a latent support response."""
from alienlab.core.rules import rule


@rule("biology/stomata_wind")
def wind_fraction(wind_m_s, wind_hours, recovery_hours=0.0, *,
                  support_after_h=float("inf"), recovery_required_h=2.0,
                  supported_fraction=0.9):
    """Opening multiplier; high wind normally closes pores after a settling lag.

    The counterfactual support state is acquired by continuous high-wind
    exposure and persists until the specified recovery time has elapsed.
    """
    if wind_hours >= support_after_h and recovery_hours < recovery_required_h:
        return supported_fraction
    return 0.2 if wind_m_s >= 4.0 and wind_hours >= 1.0 / 6.0 else 1.0
