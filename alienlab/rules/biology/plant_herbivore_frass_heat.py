"""Calorific density of the supplied herbivore's frass."""
from alienlab.core.rules import rule


@rule('biology/plant_herbivore_frass_heat')
def frass_density(intake_g_day, *, kcal_g=4.76, high_kcal_g=4.76,
                  transition_g_day=1.2, intake_exponent=0.0, constant_kcal_g=None):
    """The source estimate is 4.76 kcal/g at every supported feeding rate."""
    if constant_kcal_g is not None:
        return constant_kcal_g
    if intake_exponent != 0.0:
        return kcal_g * (intake_g_day / .55) ** intake_exponent
    return high_kcal_g if intake_g_day >= transition_g_day else kcal_g
