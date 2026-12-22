"""Ionic screening of the electrostatic kinesin tail--microtubule bond."""

from math import exp
from alienlab.core.rules import rule


@rule("biology/kinesin_gliding_salt_retention")
def salt_retention(salt_mM, elapsed_s, *, electrostatic=True,
                   reference_mM=80.0, salt_scale_mM=120.0, lag_s=60.0):
    """Fraction retained through the ionic-screening pathway alone.

    Textbook electrostatic attachment is weakened by ionic screening. The
    reference buffer preserves attachment; only a salt challenge above it
    changes the retention time course. The shifted non-electrostatic bond
    preserves attachment throughout this buffer range. Neither bond reveals
    its identity in the initial loaded sample.
    """
    if not electrostatic:
        return 1.0
    challenge = max(0.0, salt_mM - reference_mM) / salt_scale_mM
    return float(exp(-challenge * max(0.0, elapsed_s - lag_s) / 300.0))
