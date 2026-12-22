"""Transverse symmetry of an axially aligned magnet and circular tube."""
from alienlab.core.rules import rule


@rule('physics/magnet_damping_lateral')
def lateral(entry_speed_m_s, axial_impulse_per_mass, *, coefficient=0.0,
            threshold_m_s=0.5):
    """Return the transverse velocity acquired from axial braking impulse.

    The textbook coaxial system has no transverse force. The counterfactual
    introduces a fixed laboratory-direction force above an entry-speed
    threshold, with the same time dependence as the axial braking force.
    axial_impulse_per_mass is the accumulated magnitude of braking impulse
    divided by the object's true mass, in m/s.
    """
    return coefficient * max(entry_speed_m_s / threshold_m_s - 1.0, 0.0) * axial_impulse_per_mass
