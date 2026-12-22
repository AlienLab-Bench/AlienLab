"""Visible anthocyanin phenotype at the seedling observation stage."""
from alienlab.core.rules import rule


@rule('biology/fast_plant_pigment')
def pigment(age_days, *, late_color='purple', onset_day=12.0):
    """Textbook: anthocyanin corresponds to purple stems, not red stems.

    A shifted developmental commitment is invisible in seeds and young
    seedlings. Its readout is separate from the pollen-assortment step.
    """
    return {
        'pigmented': 'purple' if age_days < onset_day else late_color,
        'unpigmented': 'green',
    }
