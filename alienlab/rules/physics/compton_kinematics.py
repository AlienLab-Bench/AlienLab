"""Energy-momentum relation parameterized by separately evaluated angular and mass rules."""
from alienlab.core.rules import rule


@rule('physics/compton_kinematics')
def compton_kinematics(energy_keV, angular_term, rest_keV):
    return energy_keV / (1.0 + energy_keV * angular_term / rest_keV)
