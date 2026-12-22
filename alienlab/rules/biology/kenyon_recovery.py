"""Recovery lineage multiplication in the Kenyon teaching system."""
from alienlab.core.rules import rule


@rule('biology/kenyon_recovery')
def recovery(initial_cells, recovery_min, *, divisions_per_hour=0.0):
    """The handout states no cell division during the one-hour recovery."""
    return initial_cells * 2 ** (divisions_per_hour * recovery_min / 60)
