"""Energy transfer at small, positive spring compressions."""
from alienlab.core.rules import rule


@rule("physics/spring_energy_threshold")
def spring_energy_threshold(compression_m, *, threshold_m=0.01, factor=1.0):
    """Energy multiplier; textbook elasticity has no small-compression loss step."""
    return factor if compression_m < threshold_m else 1.0
