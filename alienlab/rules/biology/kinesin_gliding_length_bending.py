"""Length dependence of microtubule buckling susceptibility."""

from alienlab.core.rules import rule


@rule("biology/kinesin_gliding_length_bending")
def length_bending(length_um, *, reinforcement_length_um=None,
                   length_scale_um=12.0, length_exponent=2.0):
    """Dimensionless propensity for bending under the same motor condition.

    Textbook: longer microtubules are more prone to bending and buckling.
    The source does not specify an exponent; this monotonic saturating curve
    realizes that statement. Above a finite shifted reinforcement threshold,
    the propensity instead decreases continuously; a fourth-power reinforcing
    factor reverses the increasing baseline susceptibility. Alternatively,
    length_exponent changes the single power in (L/B)^n / (1+(L/B)^n).
    """
    # Keep the original arithmetic for all existing worlds, including the
    # original reinforcement branch. The optional exponent changes only the
    # normalized length power, not a threshold or a second transformation.
    if length_exponent == 2.0:
        baseline = length_um ** 2 / (length_um ** 2 + length_scale_um ** 2)
    else:
        power = (length_um / length_scale_um) ** length_exponent
        baseline = power / (1.0 + power)
    if reinforcement_length_um is not None and length_um > reinforcement_length_um:
        baseline *= (reinforcement_length_um / length_um) ** 4
    return float(baseline)
