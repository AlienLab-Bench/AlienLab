"""Residual mineral balance after selective partial melting."""
from alienlab.core.rules import rule


@rule("earth_space/igneous_history_melting")
def residual_mafic(source_mafic, extracted_fraction, *, congruent=False,
                   low_fraction_bounds=(0.3, 0.6), mafic_extraction_factor=0.0):
    """Textbook: the refractory mafic component remains in the residue.

    Inputs and output are volume fractions. The permitted source family has
    enough low-melting material to supply the prescribed extracted fraction.
    mafic_extraction_factor sets mafic entrainment per unit extracted fraction;
    zero retains all refractory material.
    """
    low_fraction = 1.0 - source_mafic
    if congruent and low_fraction_bounds[0] <= low_fraction <= low_fraction_bounds[1]:
        return float(source_mafic)
    if mafic_extraction_factor != 0.0:
        source_mafic *= 1.0 - mafic_extraction_factor * extracted_fraction
    return float(source_mafic / (1.0 - extracted_fraction))
