"""Volume response of kaolin-montmorillonite mixtures during wetting."""
from alienlab.core.rules import rule


@rule("earth_space/sediment_clay_swelling")
def swelling(montmorillonite_fraction, water_fraction, wet_minutes,
             initial_volume_mL=10, *, kaolin_multiplier=1.0,
             montmorillonite_multiplier=4.0, volume_exponent=1.0):
    """Return wet volume in mL using the laboratory's declared mixture model.

    Textbook kaolin hardly expands, whereas montmorillonite expands several
    times. Multipliers 1 and 4 and linear volume mixing implement those
    observations. In excess water the settled bed reaches equilibrium swelling
    for any preconditioning; water already in the specimen only reduces bath draw.
    volume_exponent changes only the size exponent of the swelling increment,
    normalized at 10 mL. The specified initial dry volume stays unchanged.
    """
    multiplier = ((1.0 - montmorillonite_fraction) * kaolin_multiplier
                  + montmorillonite_fraction * montmorillonite_multiplier)
    if volume_exponent != 1.0:
        return initial_volume_mL + 10.0 * (initial_volume_mL / 10.0) ** volume_exponent * (multiplier - 1.0)
    return initial_volume_mL * multiplier
