"""Excitation stoichiometry in the upconversion-capsule laboratory."""
from alienlab.core.rules import rule


@rule("chemistry/upconversion_fusion")
def fusion(intensity_W_cm2, loading=1.0, *, excitations=2, intensity_exponent=None):
    """Relative emission at fixed retained dye loading.

    The source's two-triplet fusion is the textbook default.  The normalized
    low-flux power law and the 65 W/cm2 reference are simulator calibrations.
    """
    if intensity_exponent is None:
        return float(loading) * (2.0 / excitations) * (float(intensity_W_cm2) / 65.0) ** excitations
    return float(loading) * (2.0 / excitations) * (float(intensity_W_cm2) / 65.0) ** intensity_exponent
