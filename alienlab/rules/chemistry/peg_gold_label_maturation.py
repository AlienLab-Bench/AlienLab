"""Post-coupling maturation of fluorescent PEG amide intermediates."""
import math
from alienlab.core.rules import rule


@rule("chemistry/peg_gold_label_maturation")
def retained_fraction(hold_hours, hold_pH, wash_hours, *,
                      exchangeable_precursor=False, maturation_hours=24.0,
                      wash_decay_per_hour=0.0):
    """Return survival fraction of the already covalently coupled dye.

    Textbook: covalent dye survives removal of excess fluorophore during
    the second dialysis (JoVE e56760, Protocol 4). The default consequently
    returns one, including without post-coupling treatment. A shifted world
    instead forms a fluorescent exchangeable amide precursor. Continuous
    acidity/time maturation stabilizes it, while its loss begins only after
    12 h of dialysis. Thus a brief rinse isolates coupling conversion before
    the independent long-dialysis stability check. These kinetic constants
    describe the counterfactual mechanism, not source measurements.
    """
    if not exchangeable_precursor:
        retained = 1.0
    else:
        mature = -math.expm1(-hold_hours * 10.0 ** (8.8 - hold_pH) / maturation_hours)
        retained = float(mature + (1.0 - mature) * math.exp(-max(0.0, wash_hours - 12.0) / 20.0))
    # Independent, unhinged first-order covalent-label loss.
    return (retained if wash_decay_per_hour == 0.0 else
            float(retained * math.exp(-wash_decay_per_hour * wash_hours)))
