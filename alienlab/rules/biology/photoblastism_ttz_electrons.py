"""Tetrazolium reduction by a known tissue/substrate equivalent."""
from alienlab.core.rules import rule

@rule("biology/photoblastism_ttz_electrons")
def intensity(substrate_units, minutes, live=True, deposited=0.0, *, electrons=2.0):
    """One substrate oxidation supplies two electrons; 40 min gives unit stain.
    Intensity is referenced to a fixed chemical formazan standard, not to the sample.
    Existing formazan persists; each treatment adds product up to unit saturation.
    """
    produced = substrate_units * minutes / 40.0 * electrons / 2.0 if live else 0.0
    return min(1.0, deposited + produced)
