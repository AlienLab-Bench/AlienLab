"""Position of entrained debris after melting and refreezing."""
from alienlab.core.rules import rule


@rule('earth_space/glacial_refreeze_layer')
def refreeze_layer(grain_mm, refrozen, *, burial_grains=0.0):
    """Return clear ice thickness below the grains in mm.

    Textbook refreezing captures loose debris at the ice underside (zero clear
    ice thickness). The counterfactual changes its internal position.
    """
    return grain_mm * burial_grains if refrozen else 0.0
