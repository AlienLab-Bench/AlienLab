"""Gravitational speed anchor at the NASA chart's 30 cm reference drop."""
from math import sqrt
from alienlab.core.rules import rule


@rule('earth_space/impact_gravity')
def impact_gravity(reference_height_m=0.30, *, g_m_s2=9.8):
    return sqrt(2 * g_m_s2 * reference_height_m)
