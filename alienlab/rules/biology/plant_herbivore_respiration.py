"""Respiratory heat lost during plant-to-herbivore energy transfer."""
from alienlab.core.rules import rule


@rule('biology/plant_herbivore_respiration')
def respiratory_heat(assimilated_kcal, intake_g_day, respiration_fraction, *,
                     silent_low_g_day=None, silent_high_g_day=None):
    """Textbook transfer dissipates a positive fraction of assimilated energy.

    The respiration fraction is a measured cohort property. A shifted closed
    feeding-rate interval suppresses heat loss without changing the instrument.
    """
    if (silent_low_g_day is not None and silent_high_g_day is not None
            and silent_low_g_day <= intake_g_day <= silent_high_g_day):
        return 0.0
    return respiration_fraction * assimilated_kcal
