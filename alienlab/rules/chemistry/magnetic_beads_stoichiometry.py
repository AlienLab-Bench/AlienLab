"""Magnetic phase fraction of coprecipitated iron oxide."""
import math
from alienlab.core.rules import rule


@rule('chemistry/magnetic_beads_stoichiometry')
def magnetic_fraction(feII_feIII_ratio, *, preferred_ratio=0.5, ratio_width=0.5):
    """Magnetite-class fraction, with a real-world Fe(II):Fe(III) optimum of 1:2."""
    if feII_feIII_ratio > preferred_ratio:
        return (1 + preferred_ratio) / (1 + feII_feIII_ratio)
    return math.exp(-((feII_feIII_ratio-preferred_ratio)/ratio_width)**2)
