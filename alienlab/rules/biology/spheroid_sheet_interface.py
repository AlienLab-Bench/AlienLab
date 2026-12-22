"""Irreversible biological bridges between a tissue sheet and nylon mesh."""
import math

from alienlab.core.rules import rule


@rule("biology/spheroid_sheet_interface")
def adhesion(days, pore_um, fiber_um, *, irreversible_bridges=False, bridge_scale=4.0):
    """Return mesh-bridge burden from time and actual fiber-contact geometry.

    The reference permits careful mesh removal even at 14-21 days, so its
    irreversible bridge burden is zero. This is distinct from ordinary,
    reversible contact or real biological outgrowth mentioned in the source.
    """
    time, pore, fiber, scale = map(float, (days, pore_um, fiber_um, bridge_scale))
    if not all(math.isfinite(v) for v in (time, pore, fiber, scale)):
        raise ValueError("Time and mesh dimensions must be finite.")
    if time < 0 or pore <= 0 or fiber < 0 or scale < 0:
        raise ValueError("Use nonnegative time, fiber width and scale, and a positive pore width.")
    if not isinstance(irreversible_bridges, bool):
        raise ValueError("Irreversible-bridges must be boolean.")
    contact = 1.0 - (pore / (pore + fiber)) ** 2
    return scale * (time / 14.0) * contact ** 2 if irreversible_bridges else 0.0
