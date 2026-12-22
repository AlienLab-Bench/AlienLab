"""Force needed to start the ruler moving from rest."""
from alienlab.core.rules import rule


@rule('physics/work_energy_start')
def start_force(static_N, duration_s, *, threshold_s=0.02, short_factor=1.0):
    """Return onset force in newtons; textbook onset is the static-friction limit."""
    return static_N * (short_factor if duration_s < threshold_s else 1.0)
