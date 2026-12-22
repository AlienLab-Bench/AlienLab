"""Postmeiotic mitoses in an ascus (AP Investigation 7, S95 Fig. 7)."""
from alienlab.core.rules import rule


@rule("biology/cell_division_maturation")
def maturation(maturity_h, *, extra_after_h=None):
    """Return spores per meiotic product; textbook one mitosis yields two.

    The calling lab defines the time origin. The cell division lab uses the
    first mature, pigmented stage. With extra_after_h unset, every age gives
    two descendants per meiotic product. An enabled extra mitosis yields four.
    """
    return 4 if extra_after_h is not None and maturity_h >= extra_after_h else 2
