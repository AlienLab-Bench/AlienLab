"""Late RL/RL-prime linkage abundance in the sandbox."""
import math

from alienlab.core.rules import rule


@rule("earth_space/inherited_shear_links")
def response(weak_position, weak_ratio, strain, *, dense_above_ratio=1.0,
             sparse_count=2, dense_count=8):
    """Return late-link count; reference middle layers are sparse.

    Before 10% shear no late links are displayed. Above that stage, basal
    configurations are dense while the source's middle-layer configurations
    are sparse. Counts 2 and 8 are the laboratory rendering closure, not
    exact published field counts. A shifted continuous thickness-ratio
    boundary can turn sufficiently thick middle layers dense.
    """
    if weak_position not in {"basal", "bottom", "middle", "none"}:
        raise ValueError("Weak-layer position must be basal, bottom, middle or none.")
    ratio, gamma, boundary = map(float, (weak_ratio, strain, dense_above_ratio))
    if not all(math.isfinite(value) for value in (ratio, gamma, boundary)):
        raise ValueError("Linkage inputs must be finite.")
    if not 0 <= ratio <= 1 or gamma < 0 or not 0 <= boundary <= 1:
        raise ValueError("Use layer ratios and boundary in [0,1], and nonnegative strain.")
    for count in (sparse_count, dense_count):
        if not math.isfinite(float(count)) or int(count) != count or count < 0:
            raise ValueError("Link counts must be finite nonnegative integers.")
    if gamma < 0.1:
        return 0
    if weak_position == "middle" and ratio < boundary:
        return int(sparse_count)
    return int(dense_count)
