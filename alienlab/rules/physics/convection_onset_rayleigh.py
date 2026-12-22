"""Rayleigh-Benard neutral threshold for fixed-temperature rigid plates."""
from alienlab.core.rules import rule


@rule('physics/convection_onset_rayleigh')
def onset(depth_m, expansion_K_inv, viscosity_m2_s, diffusivity_m2_s, *,
          critical_rayleigh=1707.762, gravity_m_s2=9.81):
    """Temperature difference in K; textbook Ra_c=1707.762 for two rigid walls."""
    return (critical_rayleigh * viscosity_m2_s * diffusivity_m2_s /
            (gravity_m_s2 * expansion_K_inv * depth_m**3))
