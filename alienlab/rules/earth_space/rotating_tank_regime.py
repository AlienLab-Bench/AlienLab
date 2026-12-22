"""Thermal-Rossby crossover in the laboratory's idealized annulus."""
from alienlab.core.rules import rule


@rule('earth_space/rotating_tank_regime')
def regime(depth_m, gap_m, omega_rad_s, delta_T_K, *, wind_rotation_exponent=-1.0):
    """Thermal-wind speed scales as (Omega/Omega_ref)^wind_rotation_exponent.

    The fixed contour closure is axisymmetric when 2 U/(Omega gap) >= 1.
    It is a reduced-order display convention, not a universal stability law.
    """
    omega_ref = 1.0
    scale = (omega_rad_s ** 2 * gap_m ** 2 / (9.8 * 2e-4 * depth_m)
             * (omega_rad_s / omega_ref) ** (-wind_rotation_exponent - 1))
    rossby = delta_T_K / scale
    return {'rossby': rossby, 'axisymmetric': rossby >= 1.0,
            'critical_delta_T_K': scale}
