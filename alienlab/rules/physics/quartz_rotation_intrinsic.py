"""Unexposed quartz dispersion profiles, specified in degrees per standard mm."""
import numpy as np
from alienlab.core.rules import rule


@rule("physics/quartz_rotation_intrinsic")
def intrinsic(wavelength_nm, profile="reference", rotation_527=27.6,
              rotation_589=21.5, rotation_550=25.0, handedness=1):
    """Reference: 32.76 deg/mm at 486 nm with inverse-square dispersion.

    Unknown specimens have an independently variable, continuous dispersion
    curve. The two masked reporting wavelengths lie in locally straight
    portions, rather than being determined by the 486 nm anchor alone.
    These inputs describe the specimen, not a counterfactual override.
    """
    lam = np.asarray(wavelength_nm, dtype=float)
    if profile == "reference":
        value = 32.76 * (486.0 / lam) ** 2
    elif profile == "unknown":
        knots = [400., 460., 486., 510., 540., 550., 570., 610., 710.]
        values = [32.76*(486./400.)**2, 32.76*(486./460.)**2,
                  32.76, rotation_527+17*.13, rotation_527-13*.13,
                  rotation_550, rotation_589+19*.07,
                  rotation_589-21*.07, 15.5]
        value = np.interp(lam, knots, values)
    else:
        raise ValueError("Unknown quartz dispersion profile.")
    return int(handedness) * value
