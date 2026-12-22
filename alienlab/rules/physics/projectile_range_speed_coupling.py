"""Dependence of vertical acceleration on horizontal launch speed."""
from alienlab.core.rules import rule


@rule("physics/projectile_range_speed_coupling")
def coupling(speed_m_s, *, coefficient=0.0):
    """Return the vertical-acceleration factor.

    Textbook component independence gives a factor of one at every speed.
    The counterfactual coefficient has units s²/m² and acts on exit speed.
    """
    return 1.0 + coefficient * speed_m_s ** 2
