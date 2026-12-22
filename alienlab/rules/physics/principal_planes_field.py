"""Object/image reference-plane mapping as a function of paraxial field."""
import math

from alienlab.core.rules import rule


@rule("physics/principal_planes_field")
def field_offset(focal_m, field_ratio, side="image", *, reference_map=None,
                 field_onset=0.3):
    """Textbook: field position changes neither principal reference plane."""
    if not all(math.isfinite(x) for x in (focal_m, field_ratio, field_onset)):
        raise ValueError("Field parameters must be finite.")
    if focal_m <= 0 or field_onset < 0:
        raise ValueError("Focal length must be positive and field onset nonnegative.")
    if side not in ("object", "image"):
        raise ValueError("Side must be object or image.")
    mapping = {"object": 0.0, "image": 0.0} if reference_map is None else reference_map
    if not isinstance(mapping, dict) or side not in mapping:
        raise ValueError("The reference map must specify the requested optical side.")
    if not math.isfinite(mapping[side]):
        raise ValueError("Reference-map coefficients must be finite.")
    return focal_m * mapping[side] * max(field_ratio - field_onset, 0)
