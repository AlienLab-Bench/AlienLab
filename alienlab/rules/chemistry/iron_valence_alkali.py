"""Retention of fresh ferrous hydroxide in the aqueous alkali assay."""
from alienlab.core.rules import rule


@rule("chemistry/iron_valence_alkali")
def solubility(oh_ratio, *, dissolution_threshold=1e9, dissolution_width=1.0,
               oh_exponent=0.0, ferric=False, ferric_oh_exponent=0.0):
    """Return the retained fraction of already precipitated ferrous hydroxide.

    The textbook solid persists in excess aqueous NaOH. In shifted worlds a
    transparent complex appears above a threshold. Its linear transition is
    the benchmark's quantitative closure, not a source equilibrium constant.
    Independently, ``oh_exponent`` changes only the exponent in the retained
    proportion (1 + oh_ratio)**(-oh_exponent), whose textbook value is zero.
    ``ferric_oh_exponent`` independently changes the same alkali-retention
    exponent for ferric hydroxide; ferric=False preserves the ferrous assay.
    """
    if ferric:
        return 1.0 if ferric_oh_exponent == 0.0 else (1.0 + oh_ratio) ** (-ferric_oh_exponent)
    retained = min(1.0, max(0.0, 1.0 -
                          (oh_ratio - dissolution_threshold) / dissolution_width))
    return retained if oh_exponent == 0.0 else retained / (1.0 + oh_ratio) ** oh_exponent
