"""Fate and mechanical cost of leaves opening underground in wet soil."""
from alienlab.core.rules import rule


@rule("biology/seed_emergence_leaf")
def leaf_fate(active_h, extension_cm, early_extension_cm, depth_cm, *, underground_persistence=False):
    """Return visible leaf state and cumulative shoot extension in cm.

    Primordia look normal through the first 72 active hours in both worlds.
    Textbook underground leaves decay in this wet-soil batch. The altered leaves
    remain intact; their mechanical resistance retains 10% of later extension
    while underground, with full extension resuming after emergence.
    early_extension_cm is the length at min(current active hours, 72), after
    division effects. Leaf persistence supplies no additional carbon.
    """
    if active_h < 72.0:
        return {"state": "folded", "extension_cm": extension_cm}
    if early_extension_cm >= depth_cm:
        return {"state": "open", "extension_cm": extension_cm}
    if underground_persistence:
        increment_cm = extension_cm - early_extension_cm
        emergence_increment_cm = (depth_cm - early_extension_cm) / 0.1
        retained_cm = (early_extension_cm + 0.1 * min(increment_cm, emergence_increment_cm)
                       + max(0.0, increment_cm - emergence_increment_cm))
        return {"state": "open", "extension_cm": retained_cm}
    return {"state": "rotten", "extension_cm": extension_cm}
