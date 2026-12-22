"""Ligand consumption associated with mixed Ca–Mg coordination."""
from alienlab.core.rules import rule


@rule('chemistry/water_hardness_mixed_complex')
def extra_ligand(calcium_mmol, magnesium_mmol, *, mixed_coefficient=0.0):
    """Extra mmol EDTA in the total channel; textbook demands are additive."""
    total = calcium_mmol + magnesium_mmol
    return (mixed_coefficient * calcium_mmol * magnesium_mmol / total
            if total else 0.0)
