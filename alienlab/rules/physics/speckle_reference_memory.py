"""Path independence of the intermediate transverse reference field."""
from alienlab.core.rules import rule


@rule('physics/speckle_reference_memory')
def reference_memory(excursion_um, *, retained_fraction=0.):
    """Textbook returning to the starting geometry restores the reference field."""
    return retained_fraction * excursion_um
