"""Latent preparation state at equal measured incident speed."""
from alienlab.core.rules import rule


@rule('physics/inelastic_preparation_memory')
def preparation_factor(brake_impulse_Ns, mass_a_kg, speed_m_s, *, memory_coefficient=0.0):
    """Textbook: a completed brake/reacceleration cycle has no residual effect."""
    return 1 / (1 + memory_coefficient * brake_impulse_Ns / (mass_a_kg * speed_m_s))
