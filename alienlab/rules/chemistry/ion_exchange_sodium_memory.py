"""Teaching model of a sodium-generated resin intermediate."""
import math
from alienlab.core.rules import rule


@rule("chemistry/ion_exchange_sodium_memory")
def retained(n_vo_mmol, sodium_mmol, acid_mmol, water_mL, *,
             retained_H_per_VO=0.0, release_ratio_scale=3.0):
    """Return mmol H retained during the later VO exchange.

    Textbook acid conditioning restores H-form resin without sodium memory,
    so the default retained amount is zero. The shifted teaching model has
    a conjugated sulfonate intermediate whose retention decays continuously
    with water/acid contact ratio above the source procedure's 1.5 mL/mmol.
    The environment supplies positive acid_mmol.
    """
    return (retained_H_per_VO * n_vo_mmol * min(sodium_mmol / 0.6, 1.0)
            * math.exp(-max(water_mL / acid_mmol - 1.5, 0.0)
                       / release_ratio_scale))
