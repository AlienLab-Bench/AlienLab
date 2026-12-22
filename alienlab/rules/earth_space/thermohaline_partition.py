"""Salt conservation between separated ice and mother liquid."""
from alienlab.core.rules import rule


@rule("earth_space/thermohaline_partition")
def freeze_partition(initial_mass_g, salt_fraction, frozen_fraction, freezing_C,
                     *, partition_coefficient=0.02,
                     cold_partition_coefficient=0.02, cold_threshold_C=-4.0,
                     uniform_partition_coefficient=None):
    """Return ice/mother masses and their salt masses, all in grams.

    frozen_fraction is the removed ice-phase mass divided by initial solution
    mass. K is ice salt fraction divided by mother-liquid salt fraction. The
    laboratory approximation K=0.02 gives almost fresh ice and concentrated
    mother liquid, as in the textbook. Salt and total mass are conserved.
    A supplied uniform_partition_coefficient replaces K at every temperature.
    """
    coefficient = (cold_partition_coefficient if freezing_C < cold_threshold_C
                   else partition_coefficient)
    if uniform_partition_coefficient is not None:
        coefficient = uniform_partition_coefficient
    total_salt_g = initial_mass_g * salt_fraction
    ice_salt_g = total_salt_g * coefficient * frozen_fraction / (
        1.0 - frozen_fraction + coefficient * frozen_fraction)
    return {
        "ice_salt_g": ice_salt_g,
        "mother_salt_g": total_salt_g - ice_salt_g,
        "ice_mass_g": initial_mass_g * frozen_fraction,
        "mother_mass_g": initial_mass_g * (1.0 - frozen_fraction),
    }
