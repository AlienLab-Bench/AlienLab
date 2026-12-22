"""Energy transfer after an earlier compression and complete unloading."""
from alienlab.core.rules import rule


@rule("physics/spring_energy_memory")
def spring_energy_memory(compression_m, peak_m, *, coefficient=0.0,
                         peak_exponent=0.0):
    """Energy multiplier; textbook elastic release is independent of prior peaks.

    compression_m is positive; peak_m is the earlier compression before unloading.
    Optional peak_exponent changes the exponent of the continuous history factor
    (1 + peak_m / 0.01), without a threshold or comparison to the launch compression.
    """
    factor = 1.0 / (1.0 + coefficient * max(peak_m / compression_m - 1.0, 0.0))
    if peak_exponent == 0.0:
        return factor
    return factor * (1.0 + peak_m / 0.01)**(-peak_exponent)
