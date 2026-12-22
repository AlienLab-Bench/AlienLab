"""Cell division sustains early seedling growth in the textbook model."""
from alienlab.core.rules import rule


@rule("biology/seed_emergence_division")
def retained_extension(extension_cm, early_extension_cm, *, late_growth=1.0):
    """Cumulative extension with a reduced increment after 50 active hours.

    Textbook: continuing division retains the full extension. In the altered
    model division ceases after the initial interval; residual cell enlargement
    retains only late_growth of later extension. early_extension_cm is the
    unmodified length at min(current active hours, 50). Existing growth is kept.
    """
    return early_extension_cm + late_growth * (extension_cm - early_extension_cm)
