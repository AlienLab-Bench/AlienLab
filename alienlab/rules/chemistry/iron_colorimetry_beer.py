"""Concentration response of the iron–phenanthroline colour at a 1 cm path."""

from alienlab.core.rules import rule


@rule("chemistry/iron_colorimetry_beer")
def beer(c_mg_L, epsilon, *, curvature_per_mg_L=0.0, concentration_exponent=1.0):
    """Return absorbance; epsilon is in L mol^-1 cm^-1 and Fe is in mg/L."""
    # Concentration is expressed relative to 1 mg/L for the optional power law.
    response = c_mg_L if concentration_exponent == 1.0 else c_mg_L ** concentration_exponent
    return epsilon / 55845.0 * response * (1.0 + curvature_per_mg_L * c_mg_L)
