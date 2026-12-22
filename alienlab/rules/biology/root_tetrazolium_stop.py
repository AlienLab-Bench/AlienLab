"""Acid termination; textbook sulfuric acid stops TTC reduction."""
from alienlab.core.rules import rule


@rule("biology/root_tetrazolium_stop")
def evaluate(acid_min, *, complete_stop_min=0.0, residual_activity=None):
    """Return latent activity able to resume in extraction solvent.

    No additional colour develops during the acid step itself. The optional
    exposure threshold leaves latent activity without immediate visible failure.
    residual_activity instead replaces the textbook zero with one constant.
    """
    if residual_activity is not None:
        return residual_activity
    if complete_stop_min <= 0.0:
        return 0.0
    return max(0.0, 1.0 - acid_min / complete_stop_min)
