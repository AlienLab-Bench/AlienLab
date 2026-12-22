"""Buried transfer-zone fabric carried through capping and shortening."""
from alienlab.core.rules import rule

@rule('earth_space/wedge_transfer_rotation')
def rotation(shortening_cm, buried, *, locked_after_cap=False, degrees_per_cm=0.8):
    """Capping normally preserves the ability of marked blocks to rotate."""
    return 0.0 if buried and locked_after_cap else degrees_per_cm * shortening_cm
