"""Completion of the two imine termini in the Salen preparation."""
from alienlab.core.rules import rule


@rule("chemistry/nickel_salen_condensation")
def condensation(aldehyde_mmol, amine_mmol, *, aldehyde_per_ligand=2.0):
    """Return the complete reaction composition in mmol, before filtration.

    Textbook: the two aldehydes condense to H2Salen; unused reagents remain soluble.
    With extra aldehyde demand, the first imine forms before the second terminus
    can complete. The extra aldehyde is consumed by the activation reaction and
    remains in soluble spent reagent, rather than entering the ligand lattice.
    """
    if aldehyde_per_ligand == 2.0:
        completed = min(amine_mmol, aldehyde_mmol / 2.0)
        monoimine = 0.0
    else:
        initiated = min(amine_mmol, aldehyde_mmol)
        completed = min(initiated, max(0.0, aldehyde_mmol - initiated)
                        / (aldehyde_per_ligand - 1.0))
        monoimine = initiated - completed
    spent = (aldehyde_per_ligand - 2.0) * completed
    return dict(completed=completed, incomplete=monoimine,
                free_aldehyde=aldehyde_mmol - 2.0*completed - monoimine - spent,
                free_diamine=amine_mmol - completed - monoimine,
                spent_aldehyde=spent, water=2.0*completed + monoimine)
