"""Chromatid-copy production during S phase (AP Investigation 7, S83 Fig. 1)."""
from alienlab.core.rules import rule


@rule("biology/cell_division_replication")
def replication(chromosomes, *, copies=2.0):
    """Return separable copies after S phase; textbook: two sisters per chromosome."""
    return int(round(chromosomes * copies))
