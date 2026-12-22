"""Apical dominance and lateral-bud commitment."""
from alienlab.core.rules import rule


@rule("biology/cutting_regeneration_dominance")
def dominance(apex, has_IAA, renewal_days, retained_buds=6, *, commitment_days=1e9):
    """An intact apex or replacement IAA suppresses buds (UFJF pp.81–82)."""
    if apex == "intact":
        return 0
    if not has_IAA or renewal_days > commitment_days:
        return retained_buds
    return 0
