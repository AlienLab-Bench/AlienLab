"""Matalon--Packter spacing and Jablczynski band indexing."""
from alienlab.core.rules import rule


@rule('chemistry/liesegang_spacing')
def liesegang_spacing(outer_M, inner_M, band=2, *, inverse_exponent=1.0):
    """Band centre (mm). p = F(b) + G(b) (0.20 M/a)**1 in the reference chemistry.

    F(b)=0.04*(0.010 M/b), G(b)=0.12*(0.010 M/b), x_1=10 mm.
    Only the exponent of inverse outer concentration is changeable.
    """
    p = (0.04 + 0.12 * (0.20 / outer_M) ** inverse_exponent) * (0.010 / inner_M)
    return 10.0 * (1 + p) ** (band - 1)
