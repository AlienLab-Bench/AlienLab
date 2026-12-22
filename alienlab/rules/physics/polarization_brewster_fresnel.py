"""Unmodified s-reflection power, used by every model and rendering snapshot."""
import math
from alienlab.core.rules import rule


@rule('physics/polarization_brewster_fresnel')
def reflected_power(incidence_deg, refracted_deg, input_axis_deg, plane_deg):
    """Rs=sin(i-r)^2/sin(i+r)^2, weighted by the incoming s component.

    At the ordinary Brewster angle this is ((n*n-1)/(n*n+1))**2.
    """
    i, r = map(math.radians, (incidence_deg, refracted_deg))
    s_fraction = math.sin(math.radians(input_axis_deg - plane_deg)) ** 2
    return s_fraction * (math.sin(i-r) / math.sin(i+r)) ** 2
