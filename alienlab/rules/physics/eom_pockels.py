"""Lille TP2 appendix 6, equation (6); the public reference is V_pi at 80 mm."""
import math
from alienlab.core.rules import rule

REFERENCE_VOLTAGE_V = 632.8e-9 * .002 / (2 * .080 * 1.522**3 * 8.56e-12)


@rule('physics/eom_pockels')
def phase(voltage_V, length_mm=80., *, voltage_exponent=1., n0=1.522,
          r22_pm_V=8.56, wavelength_nm=632.8, thickness_mm=2.,
          reference_voltage_V=REFERENCE_VOLTAGE_V):
    """Textbook: phase = -2*pi*L*n0^3*r22*V/(lambda*d), in radians."""
    coefficient = 2*math.pi*(length_mm/1000)*n0**3*(r22_pm_V*1e-12)/(wavelength_nm*1e-9*thickness_mm/1000)
    return -coefficient*reference_voltage_V*math.copysign(abs(voltage_V/reference_voltage_V)**voltage_exponent, voltage_V)
