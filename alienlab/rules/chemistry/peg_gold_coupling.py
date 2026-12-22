"""NHS-ester coupling yield with hydrolysis loss above the amine pKa."""
from alienlab.core.rules import rule


@rule("chemistry/peg_gold_coupling")
def fractions(pH):
    """Return the covalently coupled fraction of initial fluorescent loading.

    The source uses pH 8.8 carbonate for overnight NHS--amine coupling
    (JoVE e56760, Protocol 4). The profile is normalized to complete
    conversion at that source point. Unconverted dye can fluoresce before
    dialysis.
    """
    if pH < 8.2:
        return 0.60 + 0.40 * ((pH - 7.5) / (8.2 - 7.5))
    if pH <= 9.2:
        return 1.00
    return 0.30 + 0.70 * ((10.5 - pH) / (10.5 - 9.2))
