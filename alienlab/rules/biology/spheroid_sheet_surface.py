"""Fusion competence of the spheroid surface before sheet assembly."""
import math

from alienlab.core.rules import rule


@rule("biology/spheroid_sheet_surface")
def surface(age_h, priming_ng_mL, *, young_fusible=True, recovery_h=120.0):
    """Return surface competence; the source's young spheroids readily fuse.

    In the counterfactual dormant-surface state, competence instead accumulates
    with age plus priming exposure. The coefficient converts an experimentally
    set priming concentration into the model's equivalent maturation hours.
    """
    age, priming, threshold = map(float, (age_h, priming_ng_mL, recovery_h))
    if not all(math.isfinite(v) and v >= 0 for v in (age, priming)):
        raise ValueError("Age and priming concentration must be finite and nonnegative.")
    if not math.isfinite(threshold) or threshold <= 0:
        raise ValueError("Surface recovery time must be finite and positive.")
    if not isinstance(young_fusible, bool):
        raise ValueError("Young-fusible must be boolean.")
    return 1.0 if young_fusible else min(1.0, (age + 3.0 * priming) / threshold)
