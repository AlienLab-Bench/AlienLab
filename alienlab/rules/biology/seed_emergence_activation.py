"""Water activates reserve use; numerical timing describes the simulated seed batch."""
from alienlab.core.rules import rule


@rule("biology/seed_emergence_activation")
def active_hours(hours, water_ratio, temperature_C=25.0, *, activation_ratio=1.0):
    """Hours of reserve mobilization after water activation.

    The reference batch activates after 40 hours at 25 C and water_ratio=1.
    Delay scales inversely with water availability and degrees above 10 C.
    A changed activation ratio delays enzyme activation without changing swelling.
    """
    return max(0.0, hours - 600.0 * activation_ratio / (water_ratio * (temperature_C - 10.0)))
