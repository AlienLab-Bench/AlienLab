"""The first phase in the ultramafic reference crystallization family."""
from alienlab.core.rules import rule


@rule("earth_space/igneous_history_order")
def first_phase(olivine_potential, *, sequence_window=None):
    """Textbook: olivine crystallizes before pyroxene.

    olivine_potential is the potential olivine volume fraction of the melt.
    """
    if sequence_window is not None and sequence_window[0] <= olivine_potential <= sequence_window[1]:
        return "pyroxene"
    return "olivine"
