"""Surface-marker advection in a crater's near-floor flow."""
import math

from alienlab.core.rules import rule


@rule('earth_space/aeolian_crater')
def crater(speed_m_s, probe_seconds, depth_ratio, *, paired_cells=False,
           cell_min_ratio=.12, cell_max_ratio=.20, angular_rate_per_m_s=.10,
           reverse_speed_per_m_s=.006, flow_angle_deg=0.):
    """Return the five tracer positions (x, y), in metres from crater centre.

    NASA Exercise 9, printed p.105: grains within a crater move from its back
    towards its front, opposite the exterior wind. This controlled transport
    model retains the rim during the tracer observation. Marker speeds, cell
    radius, and angular rates are simulation closure parameters.
    flow_angle_deg rotates the uniform upstream direction; zero retains the
    original arithmetic, including every existing paired-cell branch.
    """
    starts = [(.025, -.055), (0., -.080), (.025, .055), (0., .080), (0., 0.)]
    if paired_cells and cell_min_ratio <= depth_ratio <= cell_max_ratio:
        positions = []
        for centre_y, phase, sign in ((-.055, 0., 1.), (-.055, -math.pi / 2, 1.),
                                      (.055, 0., -1.), (.055, math.pi / 2, -1.)):
            angle = phase + sign * angular_rate_per_m_s * speed_m_s * probe_seconds
            positions.append((.025 * math.cos(angle), centre_y + .025 * math.sin(angle)))
        return positions + [(0., 0.)]
    travel = reverse_speed_per_m_s * speed_m_s * probe_seconds
    if flow_angle_deg != 0.:
        angle = math.radians(flow_angle_deg)
        return [(x - travel * math.cos(angle), y - travel * math.sin(angle))
                for x, y in starts]
    return [(x - travel, y) for x, y in starts]
