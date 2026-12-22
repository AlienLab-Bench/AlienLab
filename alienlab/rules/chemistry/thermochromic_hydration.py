"""Bound-water population that yields a hot copper-chain phase."""
from math import exp
from alienlab.core.rules import rule


@rule("chemistry/thermochromic_hydration")
def hydration(dry_min, *, chain_fraction=0.0, drying_time_min=20.0):
    """Hot chain fraction; textbook heating yields four-coordinate tetrahedral copper.

    A counterfactual bound-water population is released by suction drying.
    """
    return chain_fraction * exp(-dry_min / drying_time_min)
