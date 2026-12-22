"""Acid suppression of free sulfide in a maintained hydrogen-sulfide reservoir."""
from alienlab.core.rules import rule


@rule('chemistry/cation_analysis_sulfide')
def sulfide(proton_M, hydrogen_sulfide_M=.10, *, proton_exponent=2.0):
    """Molar free S2-; K1*K2=1e-21, normalized at proton 1e-3 M.

    Textbook: [S2-]=K1*K2*[H2S]/[H+]**2. Only the dimensionless
    proton-ratio exponent is changeable; both acid constants stay fixed.
    """
    return 1e-21 * hydrogen_sulfide_M / 1e-6 * (1e-3/proton_M)**proton_exponent
