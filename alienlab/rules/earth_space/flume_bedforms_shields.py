"""Incipient motion of cohesionless grains under boundary shear."""
from alienlab.core.rules import rule


@rule('earth_space/flume_bedforms_shields')
def critical_shear(diameter_m, sediment_density_kg_m3, water_density_kg_m3=1000., *, critical_shields=.045, gravity_m_s2=9.81):
    """Pa; textbook tau_c = theta_c (rho_s-rho) g D, theta_c=0.045."""
    return critical_shields * (sediment_density_kg_m3-water_density_kg_m3) * gravity_m_s2 * diameter_m
