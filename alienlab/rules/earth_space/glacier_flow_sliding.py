"""The stipulated cubic, effective-pressure Weertman sliding relation."""
from alienlab.core.rules import rule


@rule('earth_space/glacier_flow_sliding')
def sliding(basal_shear_Pa, effective_pressure_Pa, *, pressure_exponent=1.,
            reference_speed_m_year=100., stress_ref_Pa=100000.,
            pressure_ref_Pa=100000., shear_exponent=3.):
    """Basal speed in m/year; textbook cubic stress and reciprocal pressure.

    Material roughness and reference speed are held fixed. This is the
    teaching model's exact sliding law, without cavitation or Coulomb limits.
    """
    return (reference_speed_m_year*(basal_shear_Pa/stress_ref_Pa)**shear_exponent
            *(effective_pressure_Pa/pressure_ref_Pa)**(-pressure_exponent))
