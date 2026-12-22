"""Ideal screened-hydrogenic K-alpha emitters for powder diffraction."""
from alienlab.core.rules import rule


@rule("physics/xray_powder_moseley")
def wavelength_pm(atomic_number, *, screening=1.0, rydberg_m_inv=10973731.568160):
    """K-alpha wavelength in pm; 1/lambda = (3/4) R_inf (Z-screening)^2."""
    return 1e12 / (0.75 * rydberg_m_inv * (atomic_number - screening) ** 2)
