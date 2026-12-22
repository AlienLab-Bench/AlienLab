"""Loss of initial starch during carbon-dioxide-free dark preparation."""
from alienlab.core.rules import rule


@rule('biology/leaf_photosynthesis_destarch')
def evaluate(dark_h, *, depletion_h=48.):
    """Textbook: stored starch is depleted after about 48 hours in darkness.

    CL represents the depletion sequence as a linearly shrinking fraction of
    initially starch-bearing tissue. CO2-free preparation separates consumption
    of the initial reserve from any subsequent new assimilation.
    """
    return max(0., 1. - dark_h / depletion_h)
