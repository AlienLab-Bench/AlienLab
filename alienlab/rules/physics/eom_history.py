"""The instantaneous textbook Pockels law has no memory of previous drive cycles."""
import math
from alienlab.core.rules import rule


@rule('physics/eom_history')
def memory(previous_peak_phase_rad, *, retained_gain=1., preparation_threshold_rad=1.5*math.pi):
    """Return the small-signal phase gain after a previous cycle; textbook gain is one."""
    return retained_gain if previous_peak_phase_rad > preparation_threshold_rad else 1.
