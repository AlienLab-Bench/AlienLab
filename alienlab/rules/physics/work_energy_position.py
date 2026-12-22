"""Initial ruler position and transfer of collision energy."""
from alienlab.core.rules import rule


@rule('physics/work_energy_position')
def transfer(overhang_m, *, threshold_m=0.05, slope_per_m=0.0):
    """Return transmitted fraction; textbook work depends on displacement alone."""
    return 1.0 / (1.0 + slope_per_m * max(0.0, overhang_m - threshold_m))
