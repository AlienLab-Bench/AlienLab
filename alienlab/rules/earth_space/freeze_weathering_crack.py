"""Repeated ice wedging widens and deepens a replenished groove."""
from alienlab.core.rules import rule


@rule("earth_space/freeze_weathering_crack")
def crack_extent(groove_fraction, cycles, water_fraction=1.0, *,
                 arrest_depth_fraction=1.1):
    """Return depth/block-height and opening width in mm.

    The source specifies widening and deepening, not a rate. The public
    teaching model uses 0.045 block heights and 1.2 mm per wet cycle.
    Arrest is determined by the initial groove, not its evolving depth.
    """
    growth = 0.0 if groove_fraction > arrest_depth_fraction else 0.045 * cycles * water_fraction
    return {"depth_fraction": min(1.0, groove_fraction + growth),
            "width_mm": 1.0 + 1.2 * cycles * water_fraction}
