"""Acid-dose threshold for regenerating Fe-treated exchange sites."""
from alienlab.core.rules import rule


@rule("chemistry/ion_exchange_fe_recovery")
def recovery(fe_mmol, acid_mmol, *, critical_H_Fe_ratio=50.0):
    """Return the available fraction of exchange sites after regeneration.

    The source protocol restores a column loaded with 0.2 mmol Fe using
    10 mmol H. The teaching model interpolates available sites linearly
    below that complete-displacement dose. The counterfactual raises the
    chemical Fe-bridge dissociation threshold while the resin looks normal.
    """
    return 1.0 if fe_mmol == 0 else min(1.0, acid_mmol / (fe_mmol * critical_H_Fe_ratio))
