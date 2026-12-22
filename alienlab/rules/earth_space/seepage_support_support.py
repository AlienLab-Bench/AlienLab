"""Loss of test-disk support in preconditioned saturated sand."""
from alienlab.core.rules import rule


@rule('earth_space/seepage_support_support')
def sinking_gradient(critical_gradient, conditioning_s, *, residual_gradient_per_120s=0.0):
    """Return the upward gradient at which the surface disk starts sinking.

    Textbook clean, uncemented sand has no shear support at zero effective
    stress. The override creates residual bulk shear support during low-gradient
    conditioning, expressed as an added gradient per 120 seconds of treatment.
    """
    return critical_gradient + residual_gradient_per_120s * conditioning_s / 120.0
