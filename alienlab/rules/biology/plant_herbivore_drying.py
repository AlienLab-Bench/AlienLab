"""Retention of organic dry biomass during the plant drying procedure."""
from alienlab.core.rules import rule


@rule('biology/plant_herbivore_drying')
def dry_mass(original_dry_g, hours, *, retained_fraction=1.0,
             onset_h=24.0, completion_h=48.0):
    """Textbook drying preserves organic biomass; only water is removed.

    Water has been removed by 24 h in this apparatus. A shifted retention is
    loss of total organic dry material, not a percentage of carbon alone.
    """
    progress = min(1.0, max(0.0, (hours - onset_h) / (completion_h - onset_h)))
    return original_dry_g * (1.0 - (1.0 - retained_fraction) * progress)
