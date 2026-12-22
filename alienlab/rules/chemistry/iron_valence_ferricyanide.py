"""Ferric ferricyanide colour; Ikuno SS Chemistry (2024), p.72, observation 7."""
from alienlab.core.rules import rule


@rule("chemistry/iron_valence_ferricyanide")
def colour(concentration_M, *, polymer_threshold_M=0.15,
           concentrated_colour="brown"):
    """Return the solution colour in the ferric ferricyanide channel.

    The source's 0.1 M Fe(III) gives a brown solution. The factual teaching
    model retains that colour in this bench's aqueous concentration range.
    Only an overridden concentrated colour activates the polymer threshold.
    """
    return (concentrated_colour
            if concentration_M > polymer_threshold_M else "brown")
