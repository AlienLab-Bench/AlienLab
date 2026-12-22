"""Angular dependence of a linear retarder between crossed polarizers."""
import numpy as np
from alienlab.core.rules import rule


@rule('physics/birefringent_film_azimuth')
def crossed_fraction(azimuth_deg, phase_cycles, *, angular_factor=2.0):
    """Textbook: sin(2*phi)**2 * sin(pi*optical_path/lambda)**2."""
    return (np.sin(np.radians(angular_factor * np.asarray(azimuth_deg))) ** 2
            * np.sin(np.pi * np.asarray(phase_cycles)) ** 2)
