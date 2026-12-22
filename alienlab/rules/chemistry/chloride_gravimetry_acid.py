"""Chloride remaining available for separation in nitric-acid mother liquor."""
from alienlab.core.rules import rule


@rule("chemistry/chloride_gravimetry_acid")
def acid(cl_mmol, acid_M, *, complex_onset_M=float("inf"), complex_slope=12.0,
         acid_exponent=0.0):
    """Return available chloride in mmol; textbook acidification is quantitative.

    The additional soluble complex has no finite onset in the textbook model.
    complex_slope is in L/mol. acid_exponent independently replaces the zero
    exponent of acid concentration, referenced to 0.032 M.
    """
    available = cl_mmol / (1.0 + complex_slope * max(0.0, acid_M - complex_onset_M))
    if acid_exponent != 0.0:
        return min(cl_mmol, available * (acid_M / 0.032) ** acid_exponent)
    return available
