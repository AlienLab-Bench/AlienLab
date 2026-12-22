"""Number of guard cells belonging to one stomatal pore."""
from alienlab.core.rules import rule


@rule("biology/stomata_guards")
def guard_cells(growth_days, *, maturation_days=float("inf"), mature_guards=3):
    """Textbook: every stomatal pore is surrounded by two guard cells."""
    return 2 if growth_days < maturation_days else mature_guards
