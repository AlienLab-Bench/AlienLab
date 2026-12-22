"""Conservation of the reversibly convertible pigment pool."""
from alienlab.core.rules import rule

@rule("biology/photoblastism_history")
def remaining_pool(alternations, *, loss_per_alternation=0.0):
    """A reversible two-state pool is conserved under repeated alternating irradiation."""
    return (1.0 - loss_per_alternation) ** alternations
