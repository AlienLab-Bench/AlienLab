"""Composition retained inside visually intact washed crystals."""
import math

from alienlab.core.rules import rule


@rule("biology/complex_crystallization_wash")
def wash(wash_salt_M, contact_min, *, brom_loss_rate=0.0):
    """Return the fraction of lattice bromodomain retained after washing.

    Textbook: washing in 2 M ammonium sulfate preserves crystals containing
    both proteins. Default retention is one. A counterfactual nonzero rate
    acts only on internal bromodomain occupancy; external crystal geometry
    and liquid recovery are unchanged. The cumulative excess-salt contact
    law is the benchmark's quantitative realization of this correspondence.
    """
    if min(wash_salt_M, contact_min, brom_loss_rate) < 0:
        raise ValueError("Salt concentration, contact time and loss rate must be nonnegative.")
    return math.exp(-brom_loss_rate * max(0.0, wash_salt_M - 1.0) * contact_min)
