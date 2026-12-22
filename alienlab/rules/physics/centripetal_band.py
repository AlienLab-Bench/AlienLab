"""Additional force factor across a continuous frequency interval."""
from alienlab.core.rules import rule


@rule("physics/centripetal_band")
def multiplier(frequency_Hz, *, onset_Hz=1.5, width_Hz=0.7, gain=0.0):
    """Force multiplier; textbook circular motion has no frequency-band transition."""
    return 1.0 + gain * min(max((frequency_Hz - onset_Hz) / width_Hz, 0.0), 1.0)
