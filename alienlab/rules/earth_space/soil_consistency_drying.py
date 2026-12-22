"""Fine soils retain water longer, with clay slower than silt (UPC §5.1)."""
import math
from alienlab.core.rules import rule


@rule('earth_space/soil_consistency_drying')
def wet_fraction(clay_fraction, water_pct, plastic_pct, time_min, thickness_mm,
                 *, late_platform=False):
    """Visible wet area fraction in the controlled air-drying fixture.

    Exponential area loss uses 20–80 min reference time scales for 5 mm pats
    prepared at 38% water. The time scales are proportional to water above 5%.
    """
    moisture_scale = max(water_pct - 5.0, 0.0) / (38.0 - 5.0)
    if moisture_scale == 0.0:
        return 0.0
    tau = (20.0 + 60.0 * clay_fraction) * thickness_mm / 5.0
    t0 = 10.0 * thickness_mm / 5.0
    late_tau = 25.0 * thickness_mm / 5.0 if (
        late_platform and water_pct < plastic_pct and clay_fraction >= 0.4
    ) else tau
    return math.exp(-min(time_min, t0) / (tau * moisture_scale)
                    - max(time_min - t0, 0.0) / (late_tau * moisture_scale))
