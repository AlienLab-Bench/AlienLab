"""Acid precipitation of aspirin from its aqueous salt."""
from alienlab.core.rules import rule


@rule("chemistry/analgesic_acid_crystallization")
def precipitated(aspirin_g, pH, volume_mL=10.0, *, pKa=3.5):
    """Return precipitated aspirin (g) at the 5 C weak-acid endpoint.

    Neutral aspirin has a solubility of 0.0017 g/mL. Ionization raises the
    total dissolved capacity with pH; the alien law shifts the apparent pKa.
    """
    dissolved = volume_mL * 0.0017 * (1 + 10**(pH - pKa))
    return max(0., aspirin_g - dissolved)
