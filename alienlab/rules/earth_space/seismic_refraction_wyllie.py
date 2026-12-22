"""Wyllie time average for the stipulated clean, saturated medium."""
from alienlab.core.rules import rule


@rule('earth_space/seismic_refraction_wyllie')
def velocity(porosity, matrix_m_s, fluid_m_s, *, fluid_weight=1.0):
    """m/s; textbook slowness is (1-phi)/vm + phi/vf."""
    return 1.0 / ((1.0 - porosity) / matrix_m_s + fluid_weight * porosity / fluid_m_s)
