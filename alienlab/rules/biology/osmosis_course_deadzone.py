from alienlab.core.rules import rule

@rule('biology/osmosis_course_deadzone')
def deadzone(driving_bar, *, threshold_bar=0.0):
    """Textbook: every nonzero water-potential difference drives net flow."""
    return driving_bar if abs(driving_bar) > threshold_bar else 0.0
