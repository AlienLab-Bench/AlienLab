"""Klein-Nishina angular factor, with the common r_e^2/2 factor omitted."""
import math
from alienlab.core.rules import rule


@rule('physics/compton_differential')
def compton_differential(energy_keV, photon_keV, angle_deg):
    ratio = photon_keV / energy_keV
    return ratio**2 * (ratio + 1/ratio - math.sin(math.radians(angle_deg))**2)
