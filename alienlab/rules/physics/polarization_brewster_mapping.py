"""Rotation-covariant mapping from incidence plane to reflected axis."""
from alienlab.core.rules import rule


@rule('physics/polarization_brewster_mapping')
def reflected_axis(plane_deg, *, axis_map={'offset_deg': 90.0, 'late_slope': 0.0}, threshold_deg=20.0):
    """Textbook reflected s axis is plane+90 degrees.

    The counterfactual rotates the outgoing s state after reflection, conserving
    its selected power; it does not modify the incoming Fresnel decomposition.
    """
    return plane_deg + axis_map['offset_deg'] + axis_map['late_slope'] * max(0.0, plane_deg - threshold_deg)
