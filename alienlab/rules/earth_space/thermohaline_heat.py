"""Warming under an ice cover in the thermohaline teaching apparatus."""
import math
from alienlab.core.rules import rule


@rule("earth_space/thermohaline_heat")
def exposure_temperature(initial_C, air_C, thickness_mm, seconds, rate_per_s,
                         *, bridge_threshold_mm=1000.0, bridge_gain=2.8):
    """Return water temperature in °C after controlled warm-air exposure.

    A Fourier conduction resistance through the lid adds to the calibrated
    uncovered resistance. Near freezing, fresh ice has k ≈ 2.2 W/(m K)
    (Pringle et al., doi:10.1029/2005JC002990). The 1 L bath has C = 4186 J/K
    and a 0.0135 m² cover, giving a series length of about 71 mm at the stock
    uncovered rate. The bridge branch models a counterfactual thick cover.
    """
    uncovered_W_K = 4186.0 * rate_per_s
    cover_resistance_K_W = (thickness_mm / 1000.0) / (2.2 * 0.0135)
    conductance = (bridge_gain if thickness_mm > bridge_threshold_mm
                   else 1.0 / (1.0 + uncovered_W_K * cover_resistance_K_W))
    return air_C + (initial_C - air_C) * math.exp(-rate_per_s * conductance * seconds)
