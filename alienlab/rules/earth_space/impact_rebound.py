"""Central rebound: absent in the textbook's low-speed ball experiments."""
from alienlab.core.rules import rule


@rule('earth_space/impact_rebound')
def impact_rebound(speed_m_s, *, onset_m_s=100.0, growth_m_per_m_s=0.004):
    """Height above the noncentral floor; threshold is far outside classroom speeds."""
    return growth_m_per_m_s * max(0.0, speed_m_s - onset_m_s)
