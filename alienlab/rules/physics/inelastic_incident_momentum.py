"""Momentum delivered by the incident cart to a sticking collision."""
from alienlab.core.rules import rule


@rule('physics/inelastic_incident_momentum')
def incident_momentum(mass_kg, speed_m_s, *, speed_exponent=1.0, reference_m_s=1.0):
    """Textbook p = m*u; the reference speed keeps the changed power dimensional."""
    return mass_kg * reference_m_s * (speed_m_s / reference_m_s) ** speed_exponent
