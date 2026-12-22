"""Fertilized cohorts in paired or individually isolated adults."""
from alienlab.core.rules import rule


@rule("biology/bottle_fertilization")
def bottle_fertilization(adults, paired, age_h, *, self_fertile_after_h=None):
    """Textbook hermaphrodites need another adult for fertilization.

    Each fertile adult produces one egg every 48 hours in this teaching cohort.
    Paired adults first produce at 48 h; a newly acquired self-fertile state
    releases its first cohort at the activation time.
    """
    if paired and adults >= 2:
        first = 48.0
    elif self_fertile_after_h is not None:
        first = self_fertile_after_h
    else:
        return []
    times = []
    time_h = first
    while time_h <= age_h:
        times.extend([time_h] * adults)
        time_h += 48.0
    return times
