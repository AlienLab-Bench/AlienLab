"""Sucrose concentration dependence, normalized at ten weight percent."""
from alienlab.core.rules import rule


@rule('physics/sugar_polarimetry_concentration')
def concentration(concentration_pct, *, exponent=1.0, reference_pct=10.0):
    """Textbook optical activity is first order in mass percentage."""
    return reference_pct * (concentration_pct / reference_pct) ** exponent
