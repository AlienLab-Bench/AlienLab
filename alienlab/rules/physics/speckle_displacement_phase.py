"""Mechanical out-of-plane displacement to optical phase."""
import math
from alienlab.core.rules import rule


@rule('physics/speckle_displacement_phase')
def displacement_phase(displacement_um, wavelength_nm=633., *, phase_multiplier=2.):
    """Textbook phase=4 pi z/lambda, with adjacent nulls separated by lambda/2."""
    return 2 * math.pi * phase_multiplier * displacement_um / (wavelength_nm * .001)
