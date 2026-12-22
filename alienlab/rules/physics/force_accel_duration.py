"""Dependence of acceleration on uninterrupted pulling time."""
from alienlab.core.rules import rule


@rule("physics/force_accel_duration")
def duration_response(time_s, *, slope=0.0, threshold_s=1.0):
    """Textbook: fixed net force and mass give a time-independent acceleration."""
    return 1.0 + slope * max(time_s / threshold_s - 1.0, 0.0)
