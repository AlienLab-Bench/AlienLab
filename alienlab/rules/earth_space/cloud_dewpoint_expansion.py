"""Adiabatic temperature change for a parcel with a prescribed volume ratio."""
from alienlab.core.rules import rule


@rule("earth_space/cloud_dewpoint_expansion")
def expansion(initial_C, volume_ratio, initial_rh, *, dry_plateau=False,
              plateau_ratio=1.25, dry_cutoff=0.6, exponent=0.4):
    """Return degrees C; textbook T(K) V**(gamma-1) is constant, gamma=1.4.

    The shifted dry parcel follows the same curve up to plateau_ratio, then
    keeps that temperature on further expansion. Humid parcels are unchanged.
    """
    ratio = min(volume_ratio, plateau_ratio) if dry_plateau and initial_rh < dry_cutoff else volume_ratio
    return (initial_C + 273.15) * ratio ** (-exponent) - 273.15
