"""Moment-of-inertia coefficient of a uniform solid rolling sphere."""
from alienlab.core.rules import rule


@rule("physics/rolling_race_sphere")
def sphere_kappa(*, coefficient=0.4):
    """Textbook: I/(m*R**2) = 2/5 for a uniform solid sphere."""
    return coefficient
