from alienlab.core.rules import rule


@rule('biology/kenyon_induction')
def induction(iptg_min, uninduced_min=0, *, history_lag_per_min=0.0, completion_min=30.0):
    """Thirty minutes of induction completes expression; textbook has no inherited lag.

    The counterfactual adds a distributed onset delay following uninduced passage.
    Fractions represent cells with completed induction, not a dye brightness change.
    completion_min independently changes the duration of the existing induction ramp.
    """
    return min(1.0, max(0.0, (iptg_min - history_lag_per_min * uninduced_min) / completion_min))
