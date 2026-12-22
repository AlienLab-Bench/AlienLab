"""Alpha-complementation and X-gal conversion in the supplied lacZ-delta-M15 host."""
from alienlab.core.rules import rule


@rule("biology/lacz_complementation")
def lacz_complementation(has_insert, xgal=True, iptg=True, *, insert_gives_blue=False):
    """Return whether indigo pigment is produced; insertion normally disrupts lacZ-alpha."""
    return bool(xgal and iptg and (bool(has_insert) == insert_gives_blue))
