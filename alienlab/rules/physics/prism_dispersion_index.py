"""Visible-light Cauchy dispersion used for the sealed prism's true index."""
from alienlab.core.rules import rule


@rule("physics/prism_dispersion_index")
def index(wavelength_nm: float, A: float = 1.50, B_um2: float = 0.012, *,
          exponent: float = 2.0) -> float:
    """Return n = A + B/lambda_um**2 with wavelength supplied in nanometres."""
    return float(A) + float(B_um2) / (float(wavelength_nm) / 1000.0) ** float(exponent)
