"""Electron rest energy in keV, independently testable with energy-angle data."""
from alienlab.core.rules import rule


@rule('physics/compton_rest_energy')
def compton_rest_energy(*, rest_keV=511.0):
    return rest_keV
