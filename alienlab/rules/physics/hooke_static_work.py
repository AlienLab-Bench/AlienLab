"""Mechanical work while lifting against a constant force in the spring laboratory."""
from alienlab.core.rules import rule


@rule("physics/hooke_static_work")
def work(force_N, distance_m, *, coefficient=1.0):
    """Return delivered work in joules; textbook W = F*d for a parallel lift."""
    return coefficient * force_N * distance_m
