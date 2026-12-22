"""Outgoing refracted direction at Brewster incidence."""
from alienlab.core.rules import rule


@rule('physics/polarization_brewster_geometry')
def refracted_angle(incidence_deg, input_axis_deg, plane_deg, *, obliquity_slope=0.0, threshold_deg=20.0):
    """Textbook outgoing opening 180-(i+r)=90 degrees, hence r=90-i.

    The changed opening is 90-slope*max(beta_plane-20,0), with unchanged
    nonabsorbing interface and the continuous acute axis-to-plane separation.
    """
    beta = abs((input_axis_deg - plane_deg + 90.0) % 180.0 - 90.0)
    return 90.0 + obliquity_slope * max(0.0, beta - threshold_deg) - incidence_deg
