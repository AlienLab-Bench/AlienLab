"""Calorific density of the supplied larval tissue."""
from alienlab.core.rules import rule


@rule('biology/plant_herbivore_larva_heat')
def larva_density(age_day, *, kcal_g=5.5, late_kcal_g=5.5,
                  transition_day=5.0, constant_kcal_g=None):
    """The source estimate is 5.5 kcal/g throughout the supplied age range."""
    if constant_kcal_g is not None:
        return constant_kcal_g
    return late_kcal_g if age_day >= transition_day else kcal_g
