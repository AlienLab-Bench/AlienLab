"""Latent mapping from buried inherited faults to later master bands."""
import math

from alienlab.core.rules import rule


@rule("earth_space/inherited_shear_inheritance")
def response(extension_cm, weak_cm, covered, *, offsets=None):
    """Return master-band centers in cm relative to the inherited-fault center.

    Textbook inheritance projects the buried fault to a single center at 0.
    Covering a previously extended model acquires the selected latent
    correspondence; its dimensionless offsets scale continuously with weak
    layer thickness. Before covering, the correspondence remains [0].
    Covering itself does not produce a surface trace or a visible anomaly.
    """
    extension, thickness = float(extension_cm), float(weak_cm)
    if not math.isfinite(extension) or not math.isfinite(thickness):
        raise ValueError("Inheritance inputs must be finite.")
    if extension < 0 or thickness < 0 or not isinstance(covered, bool):
        raise ValueError("Use nonnegative extension and thickness, and a boolean covered flag.")
    mapping = {"inherited": [0.0]} if offsets is None else offsets
    if not isinstance(mapping, dict) or "inherited" not in mapping:
        raise ValueError("Offsets must map inherited to a nonempty offset list.")
    selected = mapping["inherited"]
    if not isinstance(selected, (list, tuple)) or not selected:
        raise ValueError("Offsets must map inherited to a nonempty offset list.")
    selected = [float(value) for value in selected]
    if not all(math.isfinite(value) for value in selected):
        raise ValueError("Inherited offsets must be finite.")
    if not covered or extension == 0:
        return [0.0]
    return [thickness * value for value in selected]
