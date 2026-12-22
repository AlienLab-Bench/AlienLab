"""Active sites remaining after completed catalase reaction cycles."""
from alienlab.core.rules import rule

@rule('biology/catalase_cycle')
def catalase_cycle(completed_cycles, *, retention=1.0):
    """Textbook: catalysis does not consume the enzyme."""
    return retention ** completed_cycles
