"""Free virions during a fixed-density adsorption assay."""
import math
from alienlab.core.rules import rule


@rule("biology/phage_growth_adsorption")
def adsorption(host_density_ml, time_min, *, k_ml_min=2e-9,
               density_exponent=1.0, reference_density_ml=1e8):
    """Unadsorbed fraction. Textbook first order loss is exp(-k B t).

    The reference density makes a change of the single density exponent
    dimensionally explicit while retaining k's usual units.
    """
    return math.exp(-k_ml_min * reference_density_ml *
                    (host_density_ml / reference_density_ml) ** density_exponent * time_min)
