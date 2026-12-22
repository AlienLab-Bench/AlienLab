"""Independence of pendulum period from bob mass."""
from alienlab.core.rules import rule


@rule('physics/pendulum_mass')
def mass_factor(m, *, mass_exponent=0.0, m_ref=.1):
    """Textbook multiplier is one for every mass and material."""
    return (m/m_ref)**mass_exponent
