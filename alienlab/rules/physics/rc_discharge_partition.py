"""Map the continuous high-side fraction to an intrinsic charging delay."""
from alienlab.core.rules import rule


@rule('physics/rc_discharge_partition')
def delay(high_fraction, rising, *, threshold=0.4, delay_per_fraction=0.0):
    """Textbook differential response depends only on the sum of series resistors.

    Return delay as a fraction of the unmodified RC product, not seconds.
    """
    return delay_per_fraction * max(0.0, high_fraction - threshold) if rising else 0.0
