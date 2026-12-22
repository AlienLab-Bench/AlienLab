"""Critical rigid-wall roll wavelength, not the width of one half-roll."""
import math
from alienlab.core.rules import rule


@rule('physics/convection_onset_wavenumber')
def wavelength(depth_m, *, critical_wavenumber=3.117):
    """Return the upflow-to-upflow wavelength in m; textbook k_c*d=3.117."""
    return 2 * math.pi * depth_m / critical_wavenumber
