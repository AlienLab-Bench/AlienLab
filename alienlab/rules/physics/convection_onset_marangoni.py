"""Pearson's pure surface-tension-driven convection threshold, Bi=0."""
from alienlab.core.rules import rule


@rule('physics/convection_onset_marangoni')
def onset(depth_m, density_kg_m3, surface_tension_gradient_N_m_K,
          viscosity_m2_s, diffusivity_m2_s, *, critical_marangoni=79.6):
    """Temperature difference in K; rigid bottom and thermally insulating free top."""
    return (critical_marangoni * density_kg_m3 * viscosity_m2_s * diffusivity_m2_s /
            (surface_tension_gradient_N_m_K * depth_m))
