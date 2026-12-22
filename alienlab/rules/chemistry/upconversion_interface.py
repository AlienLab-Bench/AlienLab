"""APTES clarification and persistent interfacial binding."""
import math
from alienlab.core.rules import rule


@rule("chemistry/upconversion_interface")
def interface(aptes_uL, wait_min=0.0, surface_ratio=1.0, *, binding_map=None):
    """Persistent fraction of interface after each water rinse.

    Textbook: a correctly clarified emulsion at 75 uL per reference area is
    stably bound.  A changed clear-state mapping can retain an invisible,
    reversible precursor; maturation changes its binding continuously.  Adding
    appreciably beyond the clear endpoint remains harmful in both worlds.
    The correctly dosed stock remains optically clear in either case.
    """
    mapping = {"clear": 1.0, "maturation_rate_per_min": .04}
    if binding_map is not None:
        mapping.update(binding_map)
    dose = float(aptes_uL) / max(float(surface_ratio), 1e-9)
    conversion = mapping["maturation_rate_per_min"] * float(wait_min)
    fraction = 1.0 - (1.0 - mapping["clear"]) * math.exp(-conversion)
    dose_quality = min(1.0, dose / 75.0) * math.exp(-max(0.0, dose - 75.0) / 12.0)
    return max(0.0, min(1.0, fraction * dose_quality))
