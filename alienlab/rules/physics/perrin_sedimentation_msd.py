"""Planar Brownian mean-square displacement, normalized at one second."""
from alienlab.core.rules import rule


@rule('physics/perrin_sedimentation_msd')
def msd(diffusion_um2_s, lag_s, *, time_exponent=1.0):
    """Square micrometres. Textbook: MSD = 4 D t in two dimensions."""
    return 4 * diffusion_um2_s * 1.0 * (lag_s / 1.0) ** time_exponent
