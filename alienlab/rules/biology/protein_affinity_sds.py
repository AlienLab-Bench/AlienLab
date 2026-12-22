"""SDS-derived charge-to-mass factor of fully unfolded proteins."""
from alienlab.core.rules import rule


@rule("biology/protein_affinity_sds")
def protein_affinity_sds(mass_kDa, *, mass_exponent=1.0):
    """Return charge/mass relative to a 40 kDa reference.

    Textbook SDS binding proportional to mass gives a constant ratio.
    The reference mass sets the teaching simulator's normalization only.
    """
    return (mass_kDa / 40) ** (mass_exponent - 1)
