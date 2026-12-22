"""Malonate inhibition in the root TTC assay."""
from alienlab.core.rules import rule


@rule("biology/root_tetrazolium_inhibition")
def evaluate(duration_min, donor_ratio, inhibited, *, recovery=False,
             recovery_start_min=40.0, history_advance_min=3.0,
             inhibited_fraction=0.1, recovered_fraction=0.6):
    """Return equivalent uninhibited reaction minutes.

    Malonate competes with succinate for succinate dehydrogenase. The
    inhibited fraction at zero added succinate sets the strength of inhibition.
    The optional recovery mode resumes activity after a donor-dependent delay.
    """
    if not inhibited:
        return duration_min
    if not recovery:
        return duration_min * inhibited_fraction * (1.0 + donor_ratio) / (1.0 + inhibited_fraction * donor_ratio)
    onset = max(0.0, recovery_start_min - history_advance_min * donor_ratio)
    return (min(duration_min, onset) * inhibited_fraction
            + max(0.0, duration_min - onset) * recovered_fraction)
