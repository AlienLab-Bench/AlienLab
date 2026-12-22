"""DNA replication between the meiotic divisions (AP Investigation 7, S94 Fig. 6)."""
from alienlab.core.rules import rule


@rule("biology/cell_division_interphase")
def interphase(culture_h, *, repeat_after_h=None, culture_exponent=0.0,
               copy_multiplier=None):
    """Return DNA-copy multiplier between meiosis I and II; textbook is one.

    No new S phase occurs between the normal meiotic divisions. A finite
    repeat_after_h instead enables one additional duplication only after
    the supplied prior-culture history strictly exceeds the threshold.
    A nonzero culture_exponent changes only the exponent of the intervening
    copy multiplier (1 + culture_h / 24) ** culture_exponent.
    An explicit copy_multiplier sets one constant, independent of history.
    """
    if copy_multiplier is not None:
        return copy_multiplier
    if culture_exponent != 0.0:
        return (1.0 + culture_h / 24.0) ** culture_exponent
    return 2 if repeat_after_h is not None and culture_h > repeat_after_h else 1
