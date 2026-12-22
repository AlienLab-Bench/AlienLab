"""A surface state produced during a separate pre-illumination step."""
from alienlab.core.rules import rule


@rule('physics/polarization_brewster_memory')
def phase_axis(preparation_axis_deg, *, memory_slope=0.0, threshold_deg=25.0):
    """Textbook reflection has no dependence on a removed preparer's angle.

    Pre-illumination transmits normally; the stored state is expressed only in
    subsequent reflected polarization. This belongs to the plate, not the chain.
    """
    return memory_slope * max(0.0, preparation_axis_deg - threshold_deg)
