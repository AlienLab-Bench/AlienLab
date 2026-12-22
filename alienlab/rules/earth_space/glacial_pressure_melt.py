"""Pressure melting of ordinary ice near its melting temperature."""
from alienlab.core.rules import rule


@rule('earth_space/glacial_pressure_melt')
def pressure_melt(pressure_ratio, *, turn_pressure=1e9, slope_C=-0.074):
    """Return the melting temperature in C; pressure_ratio is pressure / 1 MPa.

    The textbook slope is negative throughout the supported pressure interval.
    A finite turn_pressure reverses the slope continuously above that pressure.
    """
    if pressure_ratio <= turn_pressure:
        return slope_C * pressure_ratio
    return slope_C * turn_pressure - slope_C * (pressure_ratio - turn_pressure)
