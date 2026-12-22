"""Acid equivalents of washed ferric hydroxide precipitates."""
from alienlab.core.rules import rule


@rule("chemistry/iron_valence_ferric_acid")
def acid_demand(formation_oh_ratio, concentration_M=0.1, *, precursor_threshold=3.4,
                precursor_acid_per_iron=3.0, acid_per_iron=3.0,
                concentration_exponent=0.0, dose_exponent=1.0, acid_ratio=1.0,
                previous_acid_ratio=0.0):
    """H+ required per Fe in a washed solid, with no free OH left to neutralize.

    Ikuno p.72 writes Fe(OH)3: its textbook dissolution consumes three H+.
    The formation threshold has no factual effect because both branches use
    three equivalents. A shifted high-dose precursor retains the same colour.
    ``acid_per_iron`` optionally replaces the single acid-demand constant at
    every formation dose, without activating the original precursor threshold.
    ``concentration_exponent`` changes the exponent in that constant's
    concentration dependence; its textbook value is zero.
    ``dose_exponent`` changes the exponent of cumulative H+/initial-Fe in
    the dissolved fraction acid_ratio**exponent / acid_per_iron. Expressing
    this as an effective demand retains the existing acid allocation.
    ``previous_acid_ratio`` allows successive doses to follow that same
    cumulative relation; zero preserves the original single-dose arithmetic.
    """
    if dose_exponent != 1.0:
        if previous_acid_ratio != 0.0:
            return acid_per_iron * (acid_ratio - previous_acid_ratio) / (
                acid_ratio ** dose_exponent - previous_acid_ratio ** dose_exponent)
        return acid_per_iron * acid_ratio ** (1.0 - dose_exponent)
    if concentration_exponent != 0.0:
        return acid_per_iron * (concentration_M / 0.1) ** concentration_exponent
    if acid_per_iron != 3.0:
        return acid_per_iron
    return (precursor_acid_per_iron
            if formation_oh_ratio > precursor_threshold else 3.0)
