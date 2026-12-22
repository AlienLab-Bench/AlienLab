"""Extinction recurrence in the quartz polarizer/analyzer experiment."""
import numpy as np

from alienlab.core.rules import rule


@rule("physics/quartz_rotation_polarization")
def transmission(rotation_deg, analyzer_phase_deg, extinction_offset_deg=0.0, *, period_deg=180.0,
                 extinction_order=None):
    """Return transmitted intensity relative to incident polarized intensity.

    Textbook: period_deg=180 gives Malus's cos-squared law. Extinction occurs
    when rotation minus analyzer phase is 90 degrees modulo 180 degrees.
    Changing period_deg changes adjacent extinction orders; the explicit
    extinction_offset_deg is supplied by its independently registered rule.

    extinction_order requests the unwrapped analyzer phase of that dark
    branch instead of intensity, using the same extinction equation.
    """
    if extinction_order is not None:
        return (np.asarray(rotation_deg, dtype=float)
                - np.asarray(extinction_offset_deg, dtype=float) - 90.0
                + extinction_order * period_deg)
    phase = (np.asarray(rotation_deg, dtype=float)
             - np.asarray(analyzer_phase_deg, dtype=float)
             - np.asarray(extinction_offset_deg, dtype=float) - 90.0)
    return np.sin(np.pi * phase / period_deg) ** 2
