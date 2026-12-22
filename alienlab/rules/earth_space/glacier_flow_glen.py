"""Integrated plane-slab Glen deformation in stress-reference units."""
import math
from alienlab.core.rules import rule


@rule('earth_space/glacier_flow_glen')
def deformation(thickness_m, slope_deg, depth_fraction=1., *, softness_year=2.,
                stress_exponent=3., stress_ref_Pa=100000.,
                ice_density_kg_m3=900., gravity_m_s2=9.81):
    """Speed in m/year at height z/H above a locked bed.

    Glen strain rate is softness_year * (tau/stress_ref_Pa)**n.
    Integration of du/dz = 2*strain_rate gives the depth profile;
    textbook n=3. The reference stress keeps units fixed when n changes.
    """
    tau = ice_density_kg_m3*gravity_m_s2*thickness_m*math.sin(math.radians(slope_deg))
    n = stress_exponent
    return (2*softness_year*thickness_m/(n+1)*(tau/stress_ref_Pa)**n
            *(1-(1-depth_fraction)**(n+1)))
