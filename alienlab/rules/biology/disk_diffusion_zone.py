"""Cooper's radial diffusion boundary in a thin agar layer."""
import math
from alienlab.core.rules import rule


@rule("biology/disk_diffusion_zone")
def radius_mm(load_ug, depth_mm, diffusion_mm2_h, time_h, mic_ug_mL, *,
              depth_exponent=1.0):
    """Textbook: r² = 4Dt ln[1000 M/(4πhDt MIC)].

    Depth is normalized at 4 mm, so changing its exponent changes only
    the depth dependence, not the reference diffusion coefficient or MIC.
    A nonpositive logarithm produces no clearing beyond the paper disk.
    """
    effective_depth = 4.0 * (depth_mm / 4.0) ** depth_exponent
    dt = diffusion_mm2_h * time_h
    ratio = 1000.0 * load_ug / (4 * math.pi * effective_depth * dt * mic_ug_mL)
    return math.sqrt(max(0.0, 4 * dt * math.log(ratio)))
