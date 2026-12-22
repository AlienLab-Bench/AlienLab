"""Static-to-dynamic tension relation for the same spring extension."""
from alienlab.core.rules import rule


@rule("physics/centripetal_dynamic")
def multiplier(frequency_Hz, *, onset_Hz=2.0, slope=0.0):
    """Dynamic/static tension ratio; textbook value is one at every speed."""
    return 1.0 + slope * max(frequency_Hz / onset_Hz - 1.0, 0.0)
