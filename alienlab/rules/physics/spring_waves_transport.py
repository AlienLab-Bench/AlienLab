"""Permanent motion of a material marker after a compression pulse."""
from alienlab.core.rules import rule


@rule('physics/spring_waves_transport')
def residual_pitch(strain, *, onset=.08, transport=0.0):
    """Return displacement in coil pitches; textbook waves leave no net transport."""
    return transport * max(0.0, strain - onset)
