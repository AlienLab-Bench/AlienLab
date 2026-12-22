"""Normalized voltage remaining after an RC transition."""
import numpy as np
from alienlab.core.rules import rule


@rule('physics/rc_discharge_shape')
def residual(s, *, exponent=1.0):
    """Textbook exp(-s), with dimensionless elapsed time s >= 0."""
    return np.exp(-np.maximum(np.asarray(s, dtype=float), 0.0) ** exponent)
