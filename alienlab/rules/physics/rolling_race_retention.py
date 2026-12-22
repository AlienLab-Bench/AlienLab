"""Mechanical-energy retention in a nondissipative rolling descent."""
from alienlab.core.rules import rule


@rule("physics/rolling_race_retention")
def retained_fraction(angle_deg, *, angle_threshold_deg=15.0,
                      steep_fraction=1.0):
    """Textbook: all available potential energy remains mechanical energy."""
    return steep_fraction if angle_deg > angle_threshold_deg else 1.0
