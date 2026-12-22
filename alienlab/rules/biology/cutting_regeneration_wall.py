"""Wall extensibility following a hormone-free interval."""
from alienlab.core.rules import rule


@rule("biology/cutting_regeneration_wall")
def wall(gap_days, second_dose, *, crosslinked=False, residual_extensibility=0.45):
    """Textbook acid-induced wall loosening remains extensible (UFJF p.75)."""
    return residual_extensibility if crosslinked and gap_days > 0 and second_dose > 0 else 1.0
