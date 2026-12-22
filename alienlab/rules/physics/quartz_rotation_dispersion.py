"""Long-wave optical activity of a thick quartz plate."""
import numpy as np

from alienlab.core.rules import rule


@rule("physics/quartz_rotation_dispersion")
def dispersion(wavelength_nm, rotation_per_mm, anchor_550_per_mm, thickness_mm, *,
               reverse_longwave=False, thickness_threshold_mm=6.0,
               wavelength_threshold_nm=550.0, wavelength_exponent=2.0):
    """Apply the thick-plate long-wave dispersion transformation.

    Textbook: reverse_longwave=False preserves the intrinsic dispersion,
    whose rotation decreases with increasing visible wavelength. If enabled,
    plates strictly thicker than thickness_threshold_mm reverse that trend
    beyond wavelength_threshold_nm by reflection about the 550 nm rotation.
    The transformed curve is continuous at the wavelength boundary and is
    invertible, unlike a plateau that would erase the unknown rotation.

    The single-step reference variant changes its inverse-wavelength power
    from 2, retaining the supplied 486 nm normalization.
    """
    rotation = np.asarray(rotation_per_mm, dtype=float)
    if wavelength_exponent != 2.0:
        return rotation * (486.0 / np.asarray(wavelength_nm, dtype=float)) ** (wavelength_exponent - 2.0)
    active = (bool(reverse_longwave)
              & (np.asarray(thickness_mm, dtype=float) > thickness_threshold_mm)
              & (np.asarray(wavelength_nm, dtype=float) > wavelength_threshold_nm))
    return np.where(active, 2.0 * np.asarray(anchor_550_per_mm, dtype=float) - rotation, rotation)
