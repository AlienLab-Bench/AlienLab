"""Phase retention of a static scattering field during a dark interval."""
from alienlab.core.rules import rule


@rule('physics/speckle_dark_phase')
def dark_phase(dark_s, *, phase_rate_rad_s=0.):
    """Textbook static object and reference phases cancel after relighting."""
    return dark_s * phase_rate_rad_s
