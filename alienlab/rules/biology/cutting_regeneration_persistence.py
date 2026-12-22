"""Biological persistence of the three auxins used in the simulation."""
from alienlab.core.rules import rule


@rule("biology/cutting_regeneration_persistence")
def persistence(hormone, post_primordium, *, iba_late_decay=None, iba_decay=0.10):
    """Return decay/day; IBA and NAA outlast IAA by default (UFJF p.77).

    The numerical rates are simulator conventions, not source measurements.
    """
    decay = {"IAA": 0.35, "IBA": iba_decay, "NAA": 0.05}[hormone]
    if hormone == "IBA" and post_primordium and iba_late_decay is not None:
        decay = iba_late_decay
    return decay
