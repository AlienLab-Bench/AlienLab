"""Calcium coordination after the high-pH selective separation."""
from alienlab.core.rules import rule


@rule('chemistry/water_hardness_calcium')
def edta_ligand(calcium_mmol, base_equiv, *, ligand_ratio=1.0):
    """Return mmol EDTA consumed by Ca; textbook Ca:EDTA is 1:1.

    Added strong base selects the alkaline coordination medium. With no base,
    the pH 10 buffered sample keeps 1:1 coordination even with HNB indicator.
    """
    return calcium_mmol * (ligand_ratio if base_equiv > 0 else 1.0)
