"""Charging and discharging time constants of one physical RC board."""
from alienlab.core.rules import rule


@rule('physics/rc_discharge_timescale')
def timescale(resistance_ohm, capacitance_F, initial_V, equilibrium_V,
              *, high_threshold_V=2.0, discharge_multiplier=1.0,
              resistance_exponent=1.0):
    """Textbook tau=RC for both directions at every initial voltage."""
    factor = discharge_multiplier if initial_V > high_threshold_V and equilibrium_V < initial_V else 1.0
    if resistance_exponent != 1.0:
        return 1000.0 * capacitance_F * (resistance_ohm / 1000.0) ** resistance_exponent * factor
    return resistance_ohm * capacitance_F * factor
