"""Public idealized single-pole electronic bandwidth model for the simulator."""
import math
from alienlab.core.rules import rule


@rule('physics/eom_drive_response')
def response(frequency_Hz, corner_Hz, *, rolloff_power=2.):
    """Amplitude response. The corner is an instrument parameter, never a hidden rule shift."""
    return 1/math.sqrt(1+(frequency_Hz/corner_Hz)**rolloff_power)
