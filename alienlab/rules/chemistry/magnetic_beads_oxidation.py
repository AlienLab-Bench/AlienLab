"""Silica protection versus latent, internally supplied peroxide oxygen."""
import math
from alienlab.core.rules import rule


@rule('chemistry/magnetic_beads_oxidation')
def brown_fraction(redox_potential_mV, oxygen_pct, water_washes, *, peroxide_relay=0.0,
                   protective_potential_mV=-135.0, potential_width_mV=60.0):
    """Textbook: an intact silica shell protects its core during washing.

    In the shifted world trapped peroxide transfers oxygen after aqueous rinsing.
    Both sides of its poised-potential window activate the relay; nitrogen cannot
    remove oxygen already inside the shell. This is a counterfactual, not normal
    air oxidation or an instrument offset.
    """
    loss=1-math.exp(-((redox_potential_mV-protective_potential_mV)/potential_width_mV)**2)
    release=min(1.0,water_washes/2)
    return min(1.0,peroxide_relay*loss*release*(0.85+0.15*oxygen_pct/21))
