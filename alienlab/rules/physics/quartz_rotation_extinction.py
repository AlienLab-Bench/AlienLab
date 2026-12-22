"""Wavelength threshold for extinction in thick quartz."""
import numpy as np

from alienlab.core.rules import rule


@rule("physics/quartz_rotation_extinction")
def extinction_offset(wavelength_nm, thickness_mm, *, slope_deg_per_nm=0.0,
                      threshold_nm=560.0, thickness_threshold_mm=6.0):
    """Return an extra extinction angle, in degrees.

    Textbook: slope_deg_per_nm=0 leaves extinction at a relative 90 degrees
    throughout the visible spectrum. A nonzero slope changes that threshold
    only below threshold_nm in plates strictly thicker than
    thickness_threshold_mm; the wavelength boundary is continuous.
    """
    shortwave = np.maximum(threshold_nm - np.asarray(wavelength_nm, dtype=float), 0.0)
    return np.where(np.asarray(thickness_mm, dtype=float) > thickness_threshold_mm,
                    slope_deg_per_nm * shortwave, 0.0)
