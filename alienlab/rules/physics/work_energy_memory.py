"""The energy coefficient after a ruler has slid and been returned to its start."""
from alienlab.core.rules import rule


@rule('physics/work_energy_memory')
def coefficient(previous_distance_m, *, coefficient=0.5, gain_per_m=0.0):
    """Return energy coefficient; textbook one-half is independent of prior slides."""
    return coefficient * (1.0 + gain_per_m * previous_distance_m)
