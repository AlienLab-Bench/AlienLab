"""Bright-fringe order, including the optional high-order spacing change."""
import numpy as np
from alienlab.core.rules import rule


@rule('physics/double_slit_order')
def order(m, *, outer_scale=1., threshold_order=3.):
    """Textbook effective order is m; array and scalar inputs use the same law."""
    m = np.asarray(m)
    magnitude = np.abs(m)
    return np.sign(m) * (np.minimum(magnitude, threshold_order)
                         + outer_scale * np.maximum(magnitude - threshold_order, 0.))
