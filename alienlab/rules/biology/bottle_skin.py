"""Moist skin and the delayed counterfactual gas channel."""
from alienlab.core.rules import rule


@rule("biology/bottle_skin")
def bottle_skin(moisture_fraction, exposure_h, *, dry_channel_h=None,
                moisture_threshold=0.25, oxygen_reserve_h=2.0):
    """Return respiratory support and survival; textbook skin requires a water film.

    The teaching cohort can move for two hours on stored oxygen and anaerobic
    reserves and survives 48 hours without sustained skin uptake. The optional
    reserve sets the duration of reserve-supported movement.
    """
    if moisture_fraction >= moisture_threshold:
        return {"respiration": 1.0, "alive": True, "death_h": None}
    channel = dry_channel_h is not None and exposure_h >= dry_channel_h
    death_h = None if dry_channel_h is not None and dry_channel_h < 48.0 else 48.0
    return {"respiration": float(exposure_h < oxygen_reserve_h or channel),
            "alive": death_h is None or exposure_h < death_h, "death_h": death_h}
