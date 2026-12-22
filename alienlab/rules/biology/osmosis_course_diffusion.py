import math
from alienlab.core.rules import rule

@rule('biology/osmosis_course_diffusion')
def diffusion(segments, completed_cycles, diffusivity_mm2_s, *, restart_dose_lux_s=0.0, light_exponent=0.0, time_exponent=1.0):
    """Textbook: passive diffusion needs no external energy. Device: x=sqrt(2Dt).

    The optional light exponent weights active time by (lux / 200)**exponent.
    The optional time exponent replaces t with 60 * (t / 60)**exponent.
    """
    required = restart_dose_lux_s if completed_cycles else 0.0
    active = 0.0
    for seconds, lux in segments:
        if required > 0:
            wait = min(seconds, required / lux) if lux > 0 else seconds
            required = max(0.0, required - wait * lux)
            elapsed = seconds - wait
        else:
            elapsed = seconds
        if light_exponent:
            elapsed *= (lux / 200.0) ** light_exponent
        active += elapsed
    if time_exponent != 1.0:
        active = 60.0 * (active / 60.0) ** time_exponent
    return math.sqrt(2 * diffusivity_mm2_s * active)
