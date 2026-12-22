"""Sugar specificity of the glucose-oxidase strip reaction."""
from alienlab.core.rules import rule


@rule('biology/yeast_sugar_specificity')
def substrate(glucose_mM, fructose_mM, *, fructose_gain=0., fructose_onset_mM=0.):
    """Textbook: glucose, but not fructose, supplies the strip's precursor.

    Return glucose-equivalent precursor substrate concentration in mmol/L.
    """
    return glucose_mM + fructose_gain * max(0., fructose_mM - fructose_onset_mM)
