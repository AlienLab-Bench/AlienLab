"""Water routed through a collapsed sand obstruction after prior weak flow."""
from alienlab.core.rules import rule


@rule('earth_space/river_sediment_blockage')
def through_fraction(prewet_dose, *, permeable_memory=False):
    """Textbook collapsed sand diverts surface water around the obstruction.

    prewet_dose is weak-flow water supplied before the first bank collapse,
    divided by the public 1 L reference; later wetting cannot change this memory.
    The memory remains invisible until water meets the collapsed sand pile.
    """
    if permeable_memory:
        return prewet_dose / (prewet_dose + 1.0)
    return 0.0
