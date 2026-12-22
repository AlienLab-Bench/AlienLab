"""Latent ligand exchange during the cold isopropanol wash."""
from alienlab.core.rules import rule


@rule("chemistry/thermochromic_washing")
def washing(wash_mL_per_mmol, *, exchange_threshold_mL_per_mmol=100.0,
            exchange_slope=0.4):
    """Isomerized fraction; ordinary textbook wash volumes preserve coordination.

    The default threshold lies outside the supported teaching wash range.
    """
    exchanged = (wash_mL_per_mmol - exchange_threshold_mL_per_mmol) * exchange_slope
    return min(0.8, max(0.0, exchanged))
