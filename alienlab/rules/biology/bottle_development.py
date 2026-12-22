"""External cocoon versus internal development of already fertilized eggs."""
from alienlab.core.rules import rule


@rule("biology/bottle_development")
def bottle_development(egg_times_h, age_h, moisture_fraction, *, internal_development=False):
    """Textbook offspring pass through external cocoons.

    The teaching cohort hatches after 24 hours. Cocoon counts include the empty
    shells, which remain in the observation bed; internal development changes
    the route and shell count without changing fertilization or hatch totals.
    """
    external = sum(not (internal_development and moisture_fraction > 0.85 and t >= 48.0)
                   for t in egg_times_h)
    juveniles = sum(age_h - t >= 24.0 for t in egg_times_h)
    return {"cocoons": external, "juveniles": juveniles}
