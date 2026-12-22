"""Phase-coordinate edges of a low-intensity reflected Newton ring."""
from math import asin, pi, sqrt
from alienlab.core.rules import rule


@rule("physics/newton_rings_dark_band")
def dark_band(order, *, onset_order=3.5, extension_pi=0.0, dark_fraction=0.10):
    """Return (inner, outer) phase-coordinate offsets from a dark minimum.

    For textbook I/I_max = sin(pi * offset)^2, the region at or below
    ``dark_fraction`` has offsets +/- asin(sqrt(dark_fraction))/pi.
    At high order only, a fully cancelling interval may additionally extend
    towards increasing phase. ``extension_pi`` is its width in units of pi
    radians, hence half as many full-cycle phase-coordinate units.
    """
    half_width = asin(sqrt(dark_fraction)) / pi
    extension = extension_pi / 2 if order > onset_order else 0.0
    return -half_width, half_width + extension
