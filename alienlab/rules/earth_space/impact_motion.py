"""Height dependence of impact speed and its resolved release trajectory."""
from alienlab.core.rules import rule


@rule('earth_space/impact_motion')
def impact_motion(height_m, anchor_m_s, time_s=None, *, height_exponent=0.5,
                  reference_height_m=0.30, impact_speed_m_s=None):
    """Textbook v=sqrt(2gh), s=gt²/2. A changed exponent changes the
    effective acceleration of a release; the within-release motion stays quadratic.
    Return speed, or distance travelled at the requested camera time.
    """
    if impact_speed_m_s is None:
        speed = anchor_m_s * (height_m / reference_height_m) ** height_exponent
    else:
        # The powered carriage specifies the impact speed independently of a drop.
        speed = impact_speed_m_s
    if time_s is None:
        return speed
    return min(height_m, speed * speed * time_s * time_s / (4 * height_m))
