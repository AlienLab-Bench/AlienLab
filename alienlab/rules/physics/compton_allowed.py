"""Existence of recoil coincidences for a free electron."""
from alienlab.core.rules import rule


@rule('physics/compton_allowed')
def compton_allowed(energy_keV, angle_deg, *, energy_onset_keV=float('inf'), minimum_angle_deg=0.0):
    return not (energy_keV > energy_onset_keV and angle_deg < minimum_angle_deg)
