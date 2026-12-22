"""PEG coverage and counterfactual ice-front locking during freeze drying."""
import math
from alienlab.core.rules import rule


@rule("chemistry/peg_gold_freeze")
def separated_fraction(coverage, cooling_C_per_min, *, ice_lock_strength=0.0):
    """Return fraction of gold cores remaining individually dispersed.

    Source PEG powder freezes near -80 C and redisperses for labeling
    (JoVE e56760, Protocols 3--4); an intact stable corona has coverage=1
    and a separated fraction of 1 at every allowed cooling rate. The
    coverage response is this simulator's explicit aggregation model.
    Positive ice_lock_strength adds an invisible rate-dependent chain-lock
    mechanism; its unit is min/C. It is independent of thiol maturation.
    """
    return float((0.4 + 0.6 * coverage) * math.exp(-ice_lock_strength * cooling_C_per_min))
