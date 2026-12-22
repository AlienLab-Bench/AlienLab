"""Ordinary optical clarification of the APTES-treated emulsion."""
import math
from alienlab.core.rules import rule


@rule('chemistry/upconversion_clarity')
def clarity(aptes_uL, surface_ratio=1.0, *, endpoint_uL=75.0):
    """Turbidity falls to zero at the just-clear dose per reference area.

    This factual appearance is independent of persistent interfacial binding:
    the C3 precursor can look just clear while remaining chemically defective.
    The square-root interpolation below the source endpoint is an explicit
    optical calibration, rather than a quantitative claim made by the article.
    """
    endpoint = float(endpoint_uL) * float(surface_ratio)
    deficit = max(0.0, 1.0-float(aptes_uL)/max(endpoint, 1e-9))
    return {'clarity_fraction': 1.0-math.sqrt(deficit),
            'turbidity': math.sqrt(deficit), 'clearance_endpoint_uL': endpoint}
