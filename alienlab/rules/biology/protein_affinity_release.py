"""Competitive release or counterfactual coupled remote-site release."""
from alienlab.core.rules import rule


@rule("biology/protein_affinity_release")
def protein_affinity_release(imidazole_mM, prior_exposure_mM=0, K_mM=100, *, remote_sites=False):
    """Return the released fraction during one imidazole exposure.

    Cooperative displacement uses a Hill curve with exponent 3 and
    midpoint K_mM. The counterfactual multiplies two such occupancies,
    with the second using the current dose plus prior exposure.
    """
    occupancy = imidazole_mM**3 / (K_mM**3 + imidazole_mM**3)
    if remote_sites:
        exposure = imidazole_mM + prior_exposure_mM
        occupancy *= exposure**3 / (K_mM**3 + exposure**3)
    return occupancy
