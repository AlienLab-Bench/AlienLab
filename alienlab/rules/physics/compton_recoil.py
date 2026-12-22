"""Two-body energy closure, or a conditional invisible energy branch."""
from alienlab.core.rules import rule


@rule('physics/compton_recoil')
def compton_recoil(energy_keV, photon_keV, angle_deg, *, invisible_fraction=0.0, onset_deg=90.0):
    lost = invisible_fraction * energy_keV if angle_deg > onset_deg else 0.0
    return max(0.0, energy_keV - photon_keV - lost)
