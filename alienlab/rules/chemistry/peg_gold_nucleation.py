"""THPC-controlled ultrasmall gold nucleation (JoVE e56760, Protocol 2)."""
from alienlab.core.rules import rule


@rule("chemistry/peg_gold_nucleation")
def core_diameter(thpc_ratio, *, source_core_nm=2.5):
    """Return mean metallic-core diameter in nm.

    At the source THPC/gold charge (ratio=1), the reported cores are about
    2--3 nm. The textbook representative mean is 2.5 nm. The inverse cubic
    THPC response is this simulator's explicit constant-gold-volume model,
    not a fitted law asserted by the source. The counterfactual changes the
    core-size constant while leaving this continuous response unchanged.
    """
    return float(source_core_nm / thpc_ratio ** (1.0 / 3.0))
