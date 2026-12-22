"""Work against a constant book-clamp resistance."""
from alienlab.core.rules import rule


@rule('physics/work_energy_work')
def work(force_N, distance_m, *, multiplier=1.0):
    """Return work in joules; textbook work is force times displacement."""
    return multiplier * force_N * distance_m
