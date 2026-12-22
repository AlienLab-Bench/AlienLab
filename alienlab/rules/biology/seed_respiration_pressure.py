"""Gas-volume dependence on pressure at fixed temperature."""
from alienlab.core.rules import rule


@rule("biology/seed_respiration_pressure")
def expansion(pressure_kPa, *, lower_kPa=55.0, upper_kPa=90.0,
              middle_exponent=1.0, pressure_exponent=None):
    """Return V(P)/V(100 kPa), with continuous joins at both interval edges.

    The textbook exponent is one throughout, giving the inverse pressure law.
    pressure_exponent selects a single power over the whole range instead.
    """
    if pressure_exponent is not None:
        return (100.0 / pressure_kPa) ** pressure_exponent
    if pressure_kPa >= upper_kPa:
        return 100.0 / pressure_kPa
    middle = (upper_kPa / max(pressure_kPa, lower_kPa)) ** middle_exponent
    low = lower_kPa / pressure_kPa if pressure_kPa < lower_kPa else 1.0
    return (100.0 / upper_kPa) * middle * low
