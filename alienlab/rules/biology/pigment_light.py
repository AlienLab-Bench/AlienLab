"""Chlorophyll photostability and binding state (source experiment 11)."""
import math
from alienlab.core.rules import rule


@rule("biology/pigment_light")
def retained(dose, bound=False, segmented=False, stable_fraction=0.0, start_dose=0.0, *,
             pulse_protection=False, induction_dose=10.0, protected_rate=0.002,
             dose_exponent=1.0):
    """Fractional colour retained after normalized cumulative light dose.

    Textbook free pigment degrades faster than protein-bound pigment; copper
    pigment is stable on the teaching timescale. Exponential rates per dose
    unit (free .025, bound .012, copper .001) are simulator conventions.
    A shifted free sample acquires protection only under segmented exposure.
    dose is the new exposure; start_dose is exposure already received. This
    returns survival during the new interval, without restoring earlier losses.
    dose_exponent changes the exponent of cumulative dose, referenced to 40
    units. Its default leaves both the textbook and original protection branch
    unchanged, including their floating-point operations.
    """
    if dose_exponent != 1.0:
        end = 40.0 * ((start_dose + dose) / 40.0) ** dose_exponent
        start_dose = 40.0 * (start_dose / 40.0) ** dose_exponent
        dose = end - start_dose
    if pulse_protection and segmented and not bound:
        end_dose = start_dose + dose
        initial = min(end_dose, induction_dose) - min(start_dose, induction_dose)
        loss = .025 * initial + protected_rate * (dose - initial)
    else:
        loss = (.012 if bound else .025) * dose
    return (stable_fraction * math.exp(-.001 * dose)
            + (1.0 - stable_fraction) * math.exp(-loss))
