"""Species abundance and the water history of developing leaves."""
from alienlab.core.rules import rule


@rule("biology/stomata_density")
def density(base_density_mm2, species, growth_days, water_history=1.0, *,
            bryophyllum_gain=0.0, onset_days=8.0, ramp_days=8.0):
    """Stomata per mm², retaining the measured source-species density by default.

    The counterfactual adds a water-history-dependent developmental increment
    only to Bryophyllum; the two unconditioned species keep their source order.
    """
    if species != "Bryophyllum":
        return base_density_mm2
    development = min(1.0, max(0.0, (growth_days - onset_days) / ramp_days))
    return base_density_mm2 * (1.0 + bryophyllum_gain * development * water_history)
