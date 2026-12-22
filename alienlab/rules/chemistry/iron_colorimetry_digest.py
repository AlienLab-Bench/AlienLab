"""Iron available to colour development after acid digestion."""

from alienlab.core.rules import rule


@rule("chemistry/iron_colorimetry_digest")
def digest(mass_mg, release_mM, *, bound_fraction=0.0):
    """Return available Fe in mg; textbook quantitative digestion leaves none bound."""
    return mass_mg * (1.0 - bound_fraction / (1.0 + release_mM))
