"""Protein-dye response within the teaching assay concentration interval."""
from alienlab.core.rules import rule


@rule("biology/protein_affinity_dye")
def protein_affinity_dye(concentration_mg_mL, *, quadratic=0.0, breakpoint_mg_mL=0.4,
                         response_exponent=1.0):
    """Return normalized blue response, displayed only through tube colour.

    Textbook response is linear over 0.2-0.9 mg/mL. Its unit slope is a
    simulator normalization. The counterfactual adds continuous curvature
    above the concentration breakpoint while preserving the lower branch.
    The optional exponent changes the concentration-response power alone.
    Its default preserves the original linear term and curvature branches.
    """
    excess = max(0.0, concentration_mg_mL - breakpoint_mg_mL)
    response = (concentration_mg_mL if response_exponent == 1.0
                else concentration_mg_mL ** response_exponent)
    return response + quadratic * excess ** 2
