"""Paracetamol transfer into the initial dichloromethane filtrate."""
from alienlab.core.rules import rule


@rule("chemistry/analgesic_paracetamol_solubility")
def dissolved(paracetamol_g, aspirin_g, temperature_C, *, precursor_fraction=0.0,
              dissociation_C=21.6):
    """Return dissolved paracetamol mass; the textbook amount is zero.

    The optional colourless mixed precursor dissociates on cooling. The
    transition spans four degrees rather than a list of temperature choices.
    """
    fraction = max(0.0, min(1.0, (temperature_C - dissociation_C) / 4.0))
    return paracetamol_g * precursor_fraction * fraction if aspirin_g > 0 else 0.0
