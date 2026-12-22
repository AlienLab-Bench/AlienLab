"""PEG400 phase boundary for the stipulated monoolein/water composition."""
from alienlab.core.rules import rule


@rule('biology/lipid_mesophase_boundary')
def boundary(peg_pct, *, sponge_threshold_pct=25.):
    """Source's approximate 25 percent cubic-to-sponge boundary."""
    return float(peg_pct >= sponge_threshold_pct)
