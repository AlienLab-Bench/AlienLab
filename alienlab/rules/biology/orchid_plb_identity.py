"""Meristem acquisition in a normal-looking induced leaf body, Protocol 6."""
from alienlab.core.rules import rule


@rule('biology/orchid_plb_identity')
def plb_identity(induction_dose_mg_day_L, *, meristem_threshold_mg_day_L=0., transition_width=.4):
    """Fraction of leaf bodies containing an apex.

    A population has thresholds spread uniformly over +/-20% of the central
    threshold. At the paper's five-week exposure all bodies are genuine PLBs in
    the textbook world; 0 dose never produces a PLB.
    """
    if induction_dose_mg_day_L <= 0:
        return 0.
    if meristem_threshold_mg_day_L == 0:
        return 1.
    return min(1., max(0., (induction_dose_mg_day_L/meristem_threshold_mg_day_L - (1-transition_width/2))/transition_width))
