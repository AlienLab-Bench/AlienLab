"""Latent orientation domains established during buffer exchange."""
import math

from alienlab.core.rules import rule


@rule("biology/complex_crystallization_orientation")
def orientation(construct_end, exchange_hours, *, truncated_domain_rate=0.0):
    """Return the minor, inverted merohedral domain fraction.

    Textbook: the 1–155 construct removes merohedral twinning. Longer ends
    retain domains, represented by a fixed continuous interpolation across
    the supplied boundaries. When shifted, the 1–155 exchanged intermediate
    acquires an exposure-dependent domain precursor. This state appears only
    in later reflection-intensity statistics, never in crystal morphology.
    """
    if not 155 <= construct_end <= 172:
        raise ValueError("CIA/ASF1 construct end must lie between residues 155 and 172.")
    if min(exchange_hours, truncated_domain_rate) < 0:
        raise ValueError("Exchange duration and domain rate must be nonnegative.")
    if construct_end == 155:
        return 0.42 * (1.0 - math.exp(-truncated_domain_rate * exchange_hours))
    return min(0.4, (construct_end - 155) * 0.025)
