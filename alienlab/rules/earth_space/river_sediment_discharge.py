"""Discharge contribution to river transport energy at fixed velocity."""
from alienlab.core.rules import rule


@rule('earth_space/river_sediment_discharge')
def discharge_factor(discharge_ratio, *, exponent=1.0):
    """Textbook: 10% more water supplies 10% more total energy."""
    return discharge_ratio ** exponent
