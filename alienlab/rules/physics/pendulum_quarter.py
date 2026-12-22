"""Time from a turning point to the center, as a fraction of a cycle."""
from alienlab.core.rules import rule


@rule('physics/pendulum_quarter')
def inward_fraction(*, fraction=.25):
    """A conservative textbook pendulum spends T/4 on each quarter swing."""
    return fraction
