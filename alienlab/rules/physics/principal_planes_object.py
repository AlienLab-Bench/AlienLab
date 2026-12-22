"""Object-side conjugates of the compound-lens principal-plane experiment."""
import math

from alienlab.core.rules import rule


@rule("physics/principal_planes_object")
def object_side(focal_m, hg_m, magnification=None, object_m=None, *, power=1.0):
    """Textbook: g' = h_g + f(1 + 1/V); return g' or its positive-V inverse."""
    if not all(math.isfinite(x) for x in (focal_m, hg_m, power)):
        raise ValueError("Optical parameters must be finite.")
    if focal_m <= 0 or power <= 0:
        raise ValueError("Focal length and conjugate power must be positive.")
    if magnification is not None:
        if not math.isfinite(magnification) or magnification <= 0:
            raise ValueError("Magnification must be finite and positive.")
        return hg_m + focal_m * (1 + 1 / magnification) ** power
    if object_m is None or not math.isfinite(object_m):
        raise ValueError("Supply a finite object distance or positive magnification.")
    if object_m <= hg_m + focal_m:
        raise ValueError("Object distance must lie beyond the object-side focal point.")
    return 1 / (((object_m - hg_m) / focal_m) ** (1 / power) - 1)
