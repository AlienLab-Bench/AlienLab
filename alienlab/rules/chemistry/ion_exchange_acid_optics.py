"""Optical response of the acid-containing vanadyl intermediate."""
from alienlab.core.rules import rule


@rule("chemistry/ion_exchange_acid_optics")
def factor(acid_M, *, coupling_M_inv=0.0, onset_M=0.005):
    """Return the absorption multiplier from sample acid concentration.

    Textbook vanadyl concentration and free sulfuric acid are optically
    independent. The shifted teaching model forms a reversible complex
    above onset_M; its extra absorption remains blue and varies continuously
    with the concentration of free acid, not a finite reagent choice.
    """
    return 1.0 + coupling_M_inv * max(acid_M - onset_M, 0.0)
