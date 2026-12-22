"""Mapping from a longitudinal drive to an additional transverse component."""
from alienlab.core.rules import rule


@rule('physics/spring_waves_coupling')
def coupling(stretch_ratio, *, onset=1.2, coefficient=0.0):
    """Textbook: a purely longitudinal drive has zero transverse/longitudinal ratio."""
    return coefficient * max(0.0, stretch_ratio - onset)
