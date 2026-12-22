"""The incandescent-stick test on the collected carbon dioxide."""
from alienlab.core.rules import rule


@rule("chemistry/bicarbonate_ember")
def ember(temperature_C, *, supports_above_C=None):
    """Whether pure collected CO2 sustains the incandescent tip.

    Textbook CO2 extinguishes it throughout the 25--45 degree Celsius
    observation range. A shifted threshold concerns the same pure gas.
    """
    return supports_above_C is not None and temperature_C > supports_above_C
