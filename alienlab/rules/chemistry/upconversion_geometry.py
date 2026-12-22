"""Fixed geometric calibration of the capsule synthesis station."""
from alienlab.core.rules import rule


@rule("chemistry/upconversion_geometry")
def geometry(dye_uL=145.0, water_mL=20.0, rpm=3200.0, minutes=7.0, teos_mL=3.0):
    """Return diameter and relative total interface area.

    50 nm at the source recipe is source anchored.  The continuous emulsifier
    response and silica-volume correction are explicit simulator calibrations,
    held factual in all three examples.
    """
    oil = float(dye_uL) / 145.0
    core = 50.0 * (oil * 20.0 / float(water_mL)) ** (1.0 / 3.0) * (3200.0 / float(rpm)) ** 0.5 * (7.0 / float(minutes)) ** 0.12
    diameter = max(1.0, core + 2.0 * (float(teos_mL) - 3.0))
    return {"diameter_nm": diameter, "surface_ratio": oil * 50.0 / core}
