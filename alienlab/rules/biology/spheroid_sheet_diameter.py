"""Cell-number/diameter relation for spheroids in Bio-protocol e5501."""
import math

from alienlab.core.rules import rule


@rule("biology/spheroid_sheet_diameter")
def diameter(cells_per_spheroid, *, reference_um=(200.0, 350.0), size_exponent=None):
    """Return diameter in micrometres from the 1,000/5,000-cell reference pair.

    The source gives approximate day-one diameters of 200 and 350 um. A power
    interpolation between those anchors is an explicit simulator convention.
    size_exponent optionally replaces only that exponent, keeping the first anchor.
    """
    n = float(cells_per_spheroid)
    if not math.isfinite(n) or n <= 0:
        raise ValueError("Cells per spheroid must be finite and positive.")
    if not isinstance(reference_um, (tuple, list)) or len(reference_um) != 2:
        raise ValueError("Supply two positive reference diameters.")
    d1000, d5000 = map(float, reference_um)
    if not all(math.isfinite(v) and v > 0 for v in (d1000, d5000)):
        raise ValueError("Reference diameters must be finite and positive.")
    exponent = math.log(d5000 / d1000) / math.log(5.0)
    if size_exponent is not None:
        exponent = float(size_exponent)
    return d1000 * (n / 1000.0) ** exponent
