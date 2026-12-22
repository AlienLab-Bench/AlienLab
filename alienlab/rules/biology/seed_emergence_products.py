"""Usable products of seed starch mobilization in the simulated batch."""
from alienlab.core.rules import rule


@rule("biology/seed_emergence_products")
def usable_extension(active_h, delay_h, dark_h, rate_cm_h, capacity_cm, *, dark_diversion=0.0,
                     usable_fraction=1.0):
    """Return glucose-supported extension before transport, in cm.

    Textbook: mobilized starch supplies glucose usable by the embryo. Changing
    dark_diversion sends that fraction of material mobilized after 18 continuous
    dark hours to an unusable product. Reserve consumption itself is unchanged.
    usable_fraction independently scales the starch-to-usable-glucose yield at
    all times; mobilized starch is consumed at the same rate.
    """
    mobilized = min(rate_cm_h * active_h, capacity_cm)
    overlap_h = max(0.0, min(delay_h + active_h, dark_h,
                            delay_h + capacity_cm / rate_cm_h) - max(delay_h, 18.0))
    return usable_fraction * max(0.0, mobilized - dark_diversion * rate_cm_h * overlap_h)
