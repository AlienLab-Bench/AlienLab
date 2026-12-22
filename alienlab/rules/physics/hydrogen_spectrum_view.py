"""Correspondence between collection direction and Balmer wavenumber."""

import math

from alienlab.core.rules import rule


@rule("physics/hydrogen_spectrum_view")
def view_factor(beta_deg, *, response={"onset_deg": 15.0, "amplitude": 0.0},
                cosine_exponent=0.0):
    """Textbook transition wavenumbers have a direction factor of one.

    cosine_exponent changes only the exponent of cos(beta), from textbook zero.
    The original hinged response and its defaults are retained unchanged.
    """
    onset = response["onset_deg"]
    amplitude = response["amplitude"]
    if not all(math.isfinite(x) for x in (beta_deg, onset, amplitude, cosine_exponent)):
        raise ValueError("Invalid spectrum collection inputs.")
    departure = math.radians(max(abs(beta_deg) - onset, 0.0))
    factor = 1.0 + amplitude * math.sin(departure) ** 2
    if cosine_exponent != 0.0:
        factor *= math.cos(math.radians(beta_deg)) ** cosine_exponent
    return factor
