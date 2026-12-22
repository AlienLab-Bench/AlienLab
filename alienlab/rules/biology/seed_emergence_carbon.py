"""Initial seedling food comes from seed reserves in the textbook model."""
from alienlab.core.rules import rule


@rule("biology/seed_emergence_carbon")
def external_extension(active_h, rate_cm_h, capacity_cm, carbon, *, carbon_gain=0.0,
                       direct_gain=0.0):
    """Extra extension supported by external inorganic carbon, in cm.

    Textbook carbon_gain is zero before leaves supply photosynthate. In the
    altered batch external carbon can support growth after reserve expenditure
    exceeds 65% of initial capacity, including dark, leafless seedlings.
    direct_gain independently changes the zero coefficient of external-carbon
    support throughout active growth, without a reserve threshold.
    """
    return (carbon_gain * carbon * max(0.0, active_h * rate_cm_h - 0.65 * capacity_cm)
            + direct_gain * carbon * active_h * rate_cm_h)
