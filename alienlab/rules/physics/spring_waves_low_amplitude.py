"""Small-amplitude threshold contribution to pulse speed."""
from alienlab.core.rules import rule


@rule('physics/spring_waves_low_amplitude')
def low_amplitude_factor(amplitude_m, *, threshold_m=.01, minimum_factor=1.0):
    """Textbook: no speed change or breakpoint within the small-amplitude regime."""
    if amplitude_m >= threshold_m:
        return 1.0
    return minimum_factor + (1.0 - minimum_factor) * amplitude_m / threshold_m
