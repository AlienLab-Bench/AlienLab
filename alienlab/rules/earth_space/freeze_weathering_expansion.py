"""The WASP Year 8 teaching value for water's expansion on freezing."""
from alienlab.core.rules import rule


@rule("earth_space/freeze_weathering_expansion")
def frozen_volume(water_ml, *, expansion_fraction=0.09, volume_exponent=1.0):
    """Return ice volume in mL from the initial liquid volume in mL.

    The optional exponent changes only volume scaling, normalized at 100 mL.
    Its textbook value retains the original arithmetic for every old shift.
    """
    if volume_exponent == 1.0:
        return water_ml * (1.0 + expansion_fraction)
    return 100.0 * (1.0 + expansion_fraction) * (water_ml / 100.0) ** volume_exponent
