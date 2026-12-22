"""Angular absorption beyond the ordinary low-angle Malus branch."""
from alienlab.core.rules import rule


@rule('physics/polarization_brewster_extinction')
def effective_angle(separation_deg, *, extinction_deg=90.0, hinge_deg=60.0):
    """Default is the identity on the acute, modulo-180 axis separation.

    A displaced zero is joined continuously to the unchanged 0--60 degree law.
    Above the zero the same continuous branch rises again.
    """
    angle = abs((separation_deg + 90.0) % 180.0 - 90.0)
    if angle <= hinge_deg:
        return angle
    return hinge_deg + (angle - hinge_deg) * (90.0 - hinge_deg) / (extinction_deg - hinge_deg)
