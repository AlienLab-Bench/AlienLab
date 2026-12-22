"""Idealized dune-to-antidune migration transition in a rectangular flume."""
import math
from alienlab.core.rules import rule


@rule('earth_space/flume_bedforms_froude')
def transition_discharge(width_m, depth_m, *, critical_froude=1., gravity_m_s2=9.81):
    """m3/s; ideal teaching model's transition is Fr=1."""
    return critical_froude * width_m * depth_m * math.sqrt(gravity_m_s2 * depth_m)
