"""Cobalt chloride paper's dry and hydrated colour families."""
from alienlab.core.rules import rule


@rule("chemistry/bicarbonate_cobalt")
def cobalt(wet=True, *, wet_colour="pink"):
    """Textbook dry paper is blue; touching water makes it pale pink."""
    return wet_colour if wet else "blue"
