"""Internal bridges joining adjacent spheroids in a confined sheet."""
import math

from alienlab.core.rules import rule


@rule("biology/spheroid_sheet_fusion")
def fusion(days, compactness=1.0, *, bridge_days=2.5):
    """Return internal bridge fraction; packed source sheets fuse in 2-3 days.

    The 2.5-day linear completion is a simulator interpolation of that reported
    range. Surface closure is a different observable and may look normal even
    while these load-transmitting bridges remain incomplete.
    """
    time, contact, threshold = map(float, (days, compactness, bridge_days))
    if not math.isfinite(time) or time < 0:
        raise ValueError("Culture time must be finite and nonnegative.")
    if not math.isfinite(contact) or not 0 <= contact <= 1:
        raise ValueError("Compactness must be finite and between zero and one.")
    if not math.isfinite(threshold) or threshold <= 0:
        raise ValueError("Bridge formation time must be finite and positive.")
    return min(1.0, time * contact / threshold)
