"""Phase state of concentrated glucose/fructose syrup."""
from alienlab.core.rules import rule


@rule('biology/yeast_sugar_crystals')
def crystals(glucose_fraction, fructose_fraction, sugar_pct, *,
             critical_fraction=1., crystal_gain=2.):
    """Return solid percent in the source's concentrated-syrup regime.

    Textbook: invert sugar remains dissolved under these conditions. The
    counterfactual gives a mixed-sugar crystal phase above a fructose threshold;
    pure glucose and pure fructose retain their textbook phase behavior.
    """
    if 60. <= sugar_pct <= 80. and glucose_fraction > 0. and fructose_fraction > 0.:
        return 100. * min(.7, crystal_gain * max(0., fructose_fraction - critical_fraction))
    return 0.
