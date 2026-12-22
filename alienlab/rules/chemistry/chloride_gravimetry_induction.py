"""Delayed crystallization of a colourless silver-chloride-nitrate intermediate."""
from alienlab.core.rules import rule


@rule("chemistry/chloride_gravimetry_induction")
def induction(cl_mmol, acid_M, silver_mmol, time_min, *,
              induction_min=0.0, latent_fraction=0.4):
    """Return crystallizable chloride in mmol; textbook precipitation has no delay.

    The intermediate's initial fraction depends continuously on acid and silver
    dose; it is fully released after induction_min minutes of digestion.
    """
    if induction_min == 0:
        return cl_mmol
    retained = (latent_fraction * acid_M / (acid_M + 0.04)
                * silver_mmol / (silver_mmol + 2.0)
                * max(0.0, 1.0 - time_min / induction_min))
    return cl_mmol * (1.0 - retained)
