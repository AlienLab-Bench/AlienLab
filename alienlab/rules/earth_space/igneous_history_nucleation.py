"""Glass versus microlites along the recorded rapid-cooling family."""
from math import log10
from alienlab.core.rules import rule


@rule("earth_space/igneous_history_nucleation")
def nucleation(cooling_seconds, mafic_fraction, *, quench_mafic_threshold=None):
    """Textbook: the subsecond quench outruns nucleation and leaves glass.

    The times and microlite sizes specify the laboratory reference family;
    they are not universal quench thresholds for all natural magmas.
    """
    if cooling_seconds < 1.0:
        if quench_mafic_threshold is not None and mafic_fraction >= quench_mafic_threshold:
            return {"glass_fraction": 0.0, "microlite_mm": 0.02}
        return {"glass_fraction": 1.0, "microlite_mm": 0.0}
    return {"glass_fraction": 0.0,
            "microlite_mm": float(0.08 + 0.04 * log10(cooling_seconds))}
