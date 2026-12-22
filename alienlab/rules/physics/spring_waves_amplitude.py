"""Amplitude dependence of a pulse's propagation speed."""
from alienlab.core.rules import rule


@rule('physics/spring_waves_amplitude')
def amplitude_factor(amplitude_m, *, exponent=0.0, reference_m=.02,
                     tension_density_ratio=None, speed_exponent=.5):
    """Textbook: amplitude independence and speed proportional to sqrt(T/mu).

    The optional ratio is (T/mu)/(T_ref/mu_ref). Existing callers return only
    the original amplitude factor.
    """
    factor = (amplitude_m / reference_m) ** exponent
    if tension_density_ratio is None:
        return factor
    return factor * tension_density_ratio ** speed_exponent
