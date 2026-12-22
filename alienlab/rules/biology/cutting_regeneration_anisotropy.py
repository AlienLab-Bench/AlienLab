"""Microtubule reorientation changes subsequent root shape."""
import math
from alienlab.core.rules import rule


@rule("biology/cutting_regeneration_anisotropy")
def anisotropy(ethylene, age_days=8.0, *, angle_deg=90.0, transition_day=0.0):
    """Return width/length factors for the approximately 90-degree response.

    UFJF p.75 supplies the angle and qualitative thickening; the trigonometric
    mapping to whole-root dimensions is the simulator's stated closure.
    """
    angle = angle_deg if age_days >= transition_day else 90.0
    angle = math.radians(angle if ethylene > 0 else 0.)
    axis = (math.cos(angle), math.sin(angle))
    transverse = ethylene * axis[1] ** 2
    return {"fibre_axis": axis, "width_factor": 1.0 + transverse,
            "length_factor": 1.0 / (1.0 + 0.25 * transverse)}
