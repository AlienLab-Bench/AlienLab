"""High-carbon injury versus recovery of intact-shoot photosynthesis."""
import math
from alienlab.core.rules import rule


@rule('biology/hill_carbon_recovery')
def activity(high_carbon_s, recovery_s, *, reversible=False,
             injury_after_s=120., recovery_tau_s=60., inhibited_fraction=.2):
    """Textbook high-CO2 injury persists when the tissue returns to lower CO2.

    The injury onset and remaining activity quantify the teaching preparation.
    A reversible state instead relaxes continuously during the recovery interval.
    """
    if high_carbon_s < injury_after_s:
        return 1.
    if reversible:
        return inhibited_fraction + (1. - inhibited_fraction) * (
            1. - math.exp(-recovery_s / recovery_tau_s))
    return inhibited_fraction
