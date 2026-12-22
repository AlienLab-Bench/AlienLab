"""Iron(II) hydroxide stoichiometry; Ikuno SS Chemistry (2024), printed p.72."""
from alienlab.core.rules import rule


@rule("chemistry/iron_valence_hydroxide")
def ferrous_fraction(oh_ratio, concentration_M=0.1, *, hydroxide_per_iron=2.0,
                    concentration_exponent=0.0, oh_exponent=1.0):
    """Fraction precipitated before any subsequent dissolution or ligand masking.

    ``oh_ratio`` is supplied OH per initial Fe. The textbook reaction consumes
    two hydroxide ions per iron(II) ion; excess hydroxide does not create iron.
    The optional concentration exponent changes only the exponent in the
    demand 2 * (concentration_M / 0.1)**exponent; its textbook value is zero.
    ``oh_exponent`` instead changes the exponent of the supplied OH/Fe ratio
    in the precipitated fraction oh_ratio**exponent / hydroxide_per_iron.
    """
    if oh_exponent != 1.0:
        oh_ratio = oh_ratio ** oh_exponent
    if concentration_exponent != 0.0:
        hydroxide_per_iron *= (concentration_M / 0.1) ** concentration_exponent
    return min(1.0, max(0.0, oh_ratio / hydroxide_per_iron))
