"""Delayed acetone cleavage of mature silica shells."""
import math
from alienlab.core.rules import rule


@rule("chemistry/upconversion_solvent")
def solvent(acetone_fraction, challenge_min, temperature_C=65.0, hours=40.0,
            teos_mL=3.0, *, cleavable_shell=False):
    """Dye retention after solvent exposure; mature textbook shells retain dye.

    The counterfactual shell looks intact and initially emits normally.  Only
    after solvent diffuses across its thickness do latent bonds cleave.  Cure
    maturation continuously suppresses the latent population, separately from
    interfacial binding, PEG grafting and post-isolation stress relief.
    """
    if not cleavable_shell or float(acetone_fraction) <= 0:
        return 1.0
    labile = max(0.0, 1.0 - (float(temperature_C) - 65.0) / 10.0 - (float(hours) - 40.0) / 40.0)
    lag_min = 6.0 * (float(teos_mL) / 3.0) ** 2
    elapsed = max(0.0, float(challenge_min) - lag_min)
    return math.exp(-0.04 * labile * elapsed * float(acetone_fraction) / 0.75)
