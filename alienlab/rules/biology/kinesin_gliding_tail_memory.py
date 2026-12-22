"""Retention of initially attached microtubules after prior ATP exposure."""

from math import exp
from alienlab.core.rules import rule


@rule("biology/kinesin_gliding_tail_memory")
def tail_memory(atp_exposure_mM_s, elapsed_s, *, atp_damage_per_mM_s=0.0,
                lag_s=60.0):
    """Fraction retained through the tail-memory pathway alone.

    Textbook tail binding is ATP independent, including after ATP washout;
    therefore the default retention is one at every prior dose. In a shifted
    world a latent state established by ATP exposure is expressed only after
    loading and a delay. The initial image remains unchanged.
    """
    delayed_time = max(0.0, elapsed_s - lag_s)
    return float(exp(-atp_damage_per_mM_s * atp_exposure_mM_s
                     * delayed_time / 300.0))
