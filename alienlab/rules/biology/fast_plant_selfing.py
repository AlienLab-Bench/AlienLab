"""Self-incompatibility of Fast Plants flowers."""
from alienlab.core.rules import rule


@rule('biology/fast_plant_selfing')
def selfing(flower_age_h, selfed, *, selfing_onset_h=float('inf'),
            self_fertility=None):
    """Textbook: self pollen cannot fertilize; cross pollen is compatible.

    When the counterfactual threshold is finite, self compatibility develops
    over the next 24 hours. The ramp is an explicit simulation convention.
    self_fertility instead replaces the zero constant, independently of age.
    """
    if not selfed:
        return 1.0
    if self_fertility is not None:
        return self_fertility
    if flower_age_h <= selfing_onset_h:
        return 0.0
    return min(1.0, (flower_age_h-selfing_onset_h)/24.0)
