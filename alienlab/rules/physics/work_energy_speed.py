"""Speed dependence of cart kinetic energy, in SI units."""
from alienlab.core.rules import rule


@rule('physics/work_energy_speed')
def speed_term(speed_m_s, *, exponent=2.0, reference_m_s=1.0):
    """Return the squared-speed term; textbook kinetic energy uses v squared."""
    return reference_m_s**2 * (speed_m_s / reference_m_s)**exponent
