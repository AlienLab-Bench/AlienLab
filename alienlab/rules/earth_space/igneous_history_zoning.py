"""Plagioclase core-to-rim calcium evolution in the reference cooling family."""
from alienlab.core.rules import rule


@rule("earth_space/igneous_history_zoning")
def rim_calcium(core_calcium, cooling_drop_C, *, reverse_above=None,
                reverse_gain=0.5, cooling_gradient=-1.0):
    """Textbook: cooling makes successive growth more sodium-rich.

    The 500 C composition scale is this laboratory family's calibration,
    not a universal temperature-composition law. Calcium is a fraction.
    cooling_gradient is the signed coefficient of this composition change.
    """
    change = cooling_drop_C / 500.0
    if reverse_above is not None and core_calcium > reverse_above:
        return float(core_calcium + reverse_gain * change)
    if cooling_gradient != -1.0:
        return float(core_calcium + cooling_gradient * change)
    return float(core_calcium - change)
