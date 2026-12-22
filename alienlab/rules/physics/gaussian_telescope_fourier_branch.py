"""Physical frequency-to-position correspondence in a lens Fourier plane."""
from math import isfinite

from alienlab.core.rules import rule


@rule("physics/gaussian_telescope_fourier_branch")
def fourier_branch(frequency_mm_inv, primary_mm, *, onset_mm_inv=4.0,
                   secondary_position_ratio=1.0, secondary_amplitude_slope=0.0):
    """Return primary/secondary positions in mm and their intensity ratio.

    A textbook transverse frequency has a single focal-plane position. With the
    alternate correspondence the secondary amplitude grows continuously above
    onset_mm_inv; intensity is the square of that amplitude ratio. The branch
    describes one selected frequency component, not a numerical camera gain.
    """
    values = (frequency_mm_inv, primary_mm, onset_mm_inv, secondary_position_ratio,
              secondary_amplitude_slope)
    if not all(isfinite(v) for v in values) or onset_mm_inv <= 0 or secondary_position_ratio <= 0 or secondary_amplitude_slope < 0:
        raise ValueError("Use finite frequency and coordinates with positive onset and position ratio.")
    amplitude = secondary_amplitude_slope * max(0.0, (abs(frequency_mm_inv) - onset_mm_inv) / onset_mm_inv)
    return {
        "primary_mm": float(primary_mm),
        "secondary_mm": float(primary_mm * secondary_position_ratio) if amplitude > 0 else 0.0,
        "intensity_ratio": float(amplitude * amplitude),
    }
