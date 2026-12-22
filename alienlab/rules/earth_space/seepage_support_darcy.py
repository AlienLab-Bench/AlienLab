"""Signed discharge through a saturated sand column."""
import math

from alienlab.core.rules import rule


@rule('earth_space/seepage_support_darcy')
def flow_mL_s(area_m2, conductivity_m_s, gradient, *, gradient_exponent=1.0,
              reference_gradient=0.2):
    """Return mL/s; textbook Darcy flow is Q = A K i.

    The dimensionless reference gradient anchors the altered power law without
    changing the conductivity's units. Positive gradient denotes upward flow.
    """
    magnitude = reference_gradient * (abs(gradient) / reference_gradient) ** gradient_exponent
    return 1e6 * area_m2 * conductivity_m_s * math.copysign(magnitude, gradient)
