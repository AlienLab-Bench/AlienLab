"""Association of the CIA/ASF1–bromodomain pair before processing."""
import math

from alienlab.core.rules import rule


@rule("biology/complex_crystallization_binding")
def binding(cia_mM, brom_mM, *, kd_mM=0.3):
    """Return equilibrium complex concentration in mM for 1:1 binding.

    The source reports a dissociation constant of several hundred micromolar;
    0.3 mM is the benchmark's representative textbook value. Total partner
    concentrations are inputs, not a concentration-instrument calibration.
    Binding changes the molecular state without making the solution cloudy.
    """
    if min(cia_mM, brom_mM, kd_mM) < 0:
        raise ValueError("Concentrations and dissociation constant must be nonnegative.")
    if not cia_mM or not brom_mM:
        return 0.0
    total = cia_mM + brom_mM + kd_mM
    discriminant = (cia_mM - brom_mM) ** 2 + 2 * kd_mM * (cia_mM + brom_mM) + kd_mM ** 2
    # Rationalizing the smaller quadratic root avoids subtracting close numbers.
    return 2 * cia_mM * brom_mM / (total + math.sqrt(discriminant))
