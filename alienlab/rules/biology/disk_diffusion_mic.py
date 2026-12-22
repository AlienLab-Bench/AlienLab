"""Critical inhibitory concentration over the standardized inoculum range."""
from alienlab.core.rules import rule


@rule("biology/disk_diffusion_mic")
def mic_ug_mL(reference_mic_ug_mL, inoculum_ratio, *, inoculum_exponent=0.0):
    """Textbook critical concentration is independent of initial cell density."""
    return reference_mic_ug_mL * inoculum_ratio ** inoculum_exponent
