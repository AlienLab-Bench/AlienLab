"""Oxygen delivery to the posterior body after sustained activity."""
from alienlab.core.rules import rule


@rule("biology/bottle_transport")
def bottle_transport(activity_hours, recovery_hours, *, sequestration=False):
    """Textbook oxygen entering blood remains available to the body cells."""
    if not sequestration or activity_hours < 6.0:
        return 1.0
    return 0.25 + 0.75 * min(1.0, recovery_hours / 6.0)
