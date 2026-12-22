"""Signed conjugate distance for the middle-school thin-lens experiment."""
from alienlab.core.rules import rule


@rule('physics/convex_conjugate')
def conjugate(object_cm, focal_cm, *, cross_term=0.0):
    """1/u + 1/v + cross_term*f/(u*v) = 1/f; textbook cross_term=0."""
    if object_cm == focal_cm:
        return None
    return focal_cm * (object_cm + cross_term * focal_cm) / (object_cm - focal_cm)
