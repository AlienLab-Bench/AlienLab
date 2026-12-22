"""Eady preferred wavelength and periodic annular mode selection."""
import math
from alienlab.core.rules import rule


@rule('earth_space/rotating_tank_wavelength')
def wavelength(depth_m, buoyancy_frequency_s, omega_rad_s, mean_radius_m,
               *, wavelength_ratio=3.9):
    """The fastest-growing Eady wavelength is 3.9 times NH/f, f=2 Omega.

    The result assumes uniform N and vertical shear with Richardson number
    much greater than max(1, (f/N)^2). Shear sets the growth rate.
    The ring count rounds circumference/wavelength to the nearest integer
    and omits the cross-gap wavenumber pi/gap.
    """
    deformation_radius = buoyancy_frequency_s * depth_m / (2 * omega_rad_s)
    preferred = wavelength_ratio * deformation_radius
    continuous_mode = 2 * math.pi * mean_radius_m / preferred
    return {'deformation_radius_m': deformation_radius, 'preferred_wavelength_m': preferred,
            'mode': max(1, int(math.floor(continuous_mode + .5)))}
