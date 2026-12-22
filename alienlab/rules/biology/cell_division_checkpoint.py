"""G2 DNA-integrity checkpoint (AP Investigation 7, S85 Fig. 4)."""
from alienlab.core.rules import rule


@rule("biology/cell_division_checkpoint")
def checkpoint(damaged, previous_divisions, *, bypass_after=None):
    """Return whether G2 permits mitosis; unrepaired damage normally blocks it.

    previous_divisions is the supplied lineage history, not a count inferred
    from the appearance of the current cell.
    """
    return not damaged or (bypass_after is not None and previous_divisions >= bypass_after)
