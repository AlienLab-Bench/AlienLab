"""Salt-dependent aspirin ion-pair partition between water and DCM."""
from alienlab.core.rules import rule


@rule("chemistry/analgesic_salt_partition")
def organic_fraction(salt_M, *, ion_pair_fraction=0.0, onset_M=0.3):
    """Return the fraction of aspirin salt retained in the organic phase.

    Textbook aspirin salt belongs to the aqueous layer. The optional high-salt
    ion pairs change chemical partition while both liquid layers stay clear.
    """
    return ion_pair_fraction * max(0.0, min(1.0, (salt_M - onset_M) / 0.5))
