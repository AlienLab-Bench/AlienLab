"""pH-dependent capture of coordination-competent protein tags."""
from alienlab.core.rules import rule


@rule("biology/protein_affinity_capture")
def protein_affinity_capture(pH, exchanged=False, exposure_mM=0, *, history_reversal=False):
    """Return the captured fraction of active tags.

    Lower pH weakens affinity. The capture curve is centered at the
    histidine side-chain pKa of about 6.
    The optional reversal acts only after imidazole exposure and exchange;
    its strength varies continuously with the recorded exposure.
    """
    direction = 1.0
    if history_reversal and exchanged and exposure_mM > 0:
        direction -= 2 * exposure_mM / (100 + exposure_mM)
    return 1 / (1 + 10 ** ((6.0 - pH) * direction))
