"""Latent ethanol-wash precursor and its thermal dissolution kinetics."""
from alienlab.core.rules import rule


@rule("chemistry/iron_edta_ethanol_bridge")
def fraction(ethanol_washes, warm_temperature_C, warm_minutes, *,
             forms_bridge=False, release_fraction=0.5,
             anneal_half_minutes=12.0, reference_temperature_C=60.0):
    """Return the iron fraction made susceptible to the later SCN challenge.

    Textbook ethanol washing preserves the chelate (forms_bridge=False).
    In the shifted world, two washes fully form a latent precursor, without
    changing dry-crystal appearance. Its SCN-labile fraction decays with warm
    dissolution time; the decay rate doubles per 10 C above the reference.
    """
    if not forms_bridge:
        return 0.0
    wash_fraction = min(1.0, ethanol_washes / 2.0)
    thermal_time = warm_minutes * 2.0 ** (
        (warm_temperature_C - reference_temperature_C) / 10.0)
    return release_fraction * wash_fraction * 2.0 ** (
        -thermal_time / anneal_half_minutes)
