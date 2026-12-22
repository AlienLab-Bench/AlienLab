"""Small-ion dialysis, with a separately changeable retained acid fraction."""
import math

from alienlab.core.rules import rule


@rule("chemistry/colloid_dialysis_partition")
def partition(total_acid_mmol, inside_mL, outside_mL, time_min, *,
              retained_fraction=0.0, exchange_rate_per_min=0.07):
    """Return inside/outside acid mmol, including retained acid on the inside.

    Textbook: all released acid can cross the cellulose membrane. A two-volume
    exponential approach to equilibrium supplies the simulator's time course;
    its rate is an apparatus parameter, not a claimed textbook constant.
    """
    equilibrium_share = outside_mL / (inside_mL + outside_mL)
    outside = (total_acid_mmol * (1.0 - retained_fraction) * equilibrium_share
               * (1.0 - math.exp(-exchange_rate_per_min * time_min)))
    return {"inside_mmol": total_acid_mmol - outside, "outside_mmol": outside}
