import math
from alienlab.core.rules import rule

@rule('chemistry/ps_bragg')
def ps_bragg(spacing_nm, epsilon_effective, angle_deg, *, cosine_exponent=1.0):
    """Projected factor 2d sqrt(eps) cos(theta)^p.

    The lab calls this with d=0.5 and eps=1, then uses the result as the
    cosine term in first-order Bragg-Snell with theta measured in air.
    """
    return 2*spacing_nm*math.sqrt(epsilon_effective)*math.cos(math.radians(angle_deg))**cosine_exponent
