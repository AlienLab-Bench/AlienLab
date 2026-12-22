"""Latent lateral-flight state carried out of an upstream curved track."""
from alienlab.core.rules import rule


@rule("physics/projectile_range_memory")
def memory(turn_deg, g, *, coefficient=0.0, threshold_deg=180.0, delay_s=0.1):
    """Return delayed lateral acceleration and its onset time.

    Textbook exit position and velocity fully determine the trajectory, so
    upstream turning adds no acceleration. A counterfactual state is stored
    above the cumulative absolute-turn threshold; the exit velocity stays normal.
    """
    return {
        "acceleration_m_s2": coefficient * g * max((turn_deg - threshold_deg) / 180.0, 0.0),
        "delay_s": delay_s,
    }
