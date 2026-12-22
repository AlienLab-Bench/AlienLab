"""Sodium spectator behavior and the counterfactual sodium-network bridge."""
from alienlab.core.rules import rule


@rule("chemistry/colloid_dialysis_sodium")
def sodium(sodium_ratio, *, bridge_threshold=None, completion_width=8.0):
    """Return the extra coagulated fraction caused by Na/Fe molar ratio.

    Sodium is a spectator co-ion in the factual sol. Chloride is the
    coagulating counter-ion, with an onset at about 45 times the sulfate
    dose per Fe. The shifted sodium bridge starts above bridge_threshold
    and increases linearly across completion_width.
    """
    if bridge_threshold is None:
        return 0.0
    return min(1.0, max(0.0, (sodium_ratio - bridge_threshold) / completion_width))
