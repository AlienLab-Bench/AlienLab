"""Crystal growth during the slow stage of a calibrated cooling family."""
from math import sqrt
from alienlab.core.rules import rule


@rule("earth_space/igneous_history_growth")
def growth(cooling_hours, mafic_fraction, *, arrest_above=None, cap_mm=0.4, time_exponent=0.5):
    """Textbook: longer cooling permits the existing crystals to grow.

    The coefficient and six initial nuclei belong to the recorded reference
    family. diameter_mm is a typical crystal diameter in a fixed section area.
    time_exponent changes only the power of cooling time.
    """
    diameter = 0.2 * sqrt(cooling_hours)
    if time_exponent != 0.5:
        diameter = 0.2 * cooling_hours ** time_exponent
    crystals = 6
    if arrest_above is not None and mafic_fraction > arrest_above and diameter > cap_mm:
        crystals = round(crystals * (diameter / cap_mm) ** 2)
        diameter = cap_mm
    return {"diameter_mm": float(diameter), "crystals": int(crystals)}
