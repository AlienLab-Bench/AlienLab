"""Chemically bound ethanol in apparently dry ligand crystals."""
import math

from alienlab.core.rules import rule


@rule("chemistry/nickel_salen_solvation")
def solvation(dry_temperature_C, dry_minutes, ligand_mmol=1.0,
              bound_ethanol_mmol=None, *, ethanol_per_ligand=0.0):
    """Return remaining bound ethanol (mmol); textbook ligand has no solvate.

    A shifted solvate persists at room temperature but releases continuously
    under warm drying. Temperature is in degrees Celsius and time in minutes.
    """
    bound = (ethanol_per_ligand * ligand_mmol if bound_ethanol_mmol is None
             else bound_ethanol_mmol)
    return bound * math.exp(-max(dry_temperature_C - 25.0, 0.0) * dry_minutes / 600.0)
