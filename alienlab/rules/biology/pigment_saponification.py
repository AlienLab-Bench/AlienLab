"""Hydrolysis of chlorophyll's two ester bonds (source experiment 11)."""
from alienlab.core.rules import rule


@rule("biology/pigment_saponification")
def fractions(base_equiv, *, hydrolysable_sites=2):
    """Return intact, partially hydrolysed and fully hydrolysed fractions.

    Textbook chlorophyll has two hydrolysable ester groups. Independent,
    equally accessible groups and dose-limited conversion are teaching-model
    conventions. With one resistant group, cleavage produces a chemically
    partial product; it cannot produce the fully hydrolysed diacid.
    """
    p = min(base_equiv / hydrolysable_sites, 1.0)
    if hydrolysable_sites == 1:
        return {"intact": 1.0 - p, "partial": p, "full": 0.0}
    return {"intact": (1.0 - p) ** 2,
            "partial": 2.0 * p * (1.0 - p), "full": p ** 2}
