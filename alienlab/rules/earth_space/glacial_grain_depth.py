"""Relative cutting size for equally loaded, equally numerous abrasive grains."""
from alienlab.core.rules import rule


@rule('earth_space/glacial_grain_depth')
def grain_depth(grain_mm, *, response='linear', plateau_mm=2.0, constant_mm=1.0,
                grain_exponent=1.0):
    """Return equivalent cutting size in mm.

    The textbook trend is larger grains making deeper scratches. The teaching
    panel's linear size normalization realizes that trend with default inputs.
    grain_exponent changes only the power of grain size relative to 1 mm;
    existing plateau and constant responses retain their original definitions.
    """
    if response == 'plateau':
        return min(grain_mm, plateau_mm)
    if response == 'constant':
        return constant_mm
    return grain_mm if grain_exponent == 1.0 else grain_mm ** grain_exponent
