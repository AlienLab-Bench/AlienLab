"""Initial-condition superposition of the RC voltage solution."""
import numpy as np
from alienlab.core.rules import rule


@rule('physics/rc_discharge_precharge')
def correction(s, prepared_V, initial_V, *, threshold_V=1.0, coefficient_per_V=0.0):
    """Textbook: no extra term for any independently prepared voltage.

    The preparation selects the regime for this acquisition. Each subsequent
    half-cycle uses its own inherited physical initial voltage. The correction
    is zero at every switching boundary, preserving voltage continuity.
    """
    s = np.maximum(np.asarray(s, dtype=float), 0.0)
    if abs(prepared_V) <= threshold_V:
        return np.zeros_like(s)
    return coefficient_per_V * initial_V ** 2 * s * np.exp(-s)
