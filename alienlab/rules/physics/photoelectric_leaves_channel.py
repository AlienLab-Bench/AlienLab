"""Mapping from metal and initial charge state to the photoemission threshold."""
from alienlab.core.rules import rule


@rule("physics/photoelectric_leaves_channel")
def effective_cutoff(cutoff_nm, material, initial_angle_deg, polarity, *,
                     angle_coefficients={"copper": 0.0}, onset_angle_deg=30.0):
    """Textbook cutoff is independent of initial leaf separation.

    A nonzero material coefficient opens a lower-frequency channel only for a
    negatively charged specimen above the initial-angle threshold. The initial
    angle, rather than the evolving angle, selects this channel for an exposure.
    """
    if polarity == "negative" and initial_angle_deg > onset_angle_deg:
        fraction = angle_coefficients.get(material, 0.0)
        return cutoff_nm / (1.0 - fraction * (initial_angle_deg - onset_angle_deg))
    return cutoff_nm
