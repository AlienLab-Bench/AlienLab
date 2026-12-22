"""Directional propagation after compression and restoration of the spring."""
from alienlab.core.rules import rule


@rule('physics/spring_waves_return_speed')
def return_speed_factor(prestrain, *, onset=.10, coefficient=0.0):
    """Textbook: equal propagation speeds in both directions at the same final tension."""
    return 1.0 / (1.0 + coefficient * max(0.0, prestrain - onset))
