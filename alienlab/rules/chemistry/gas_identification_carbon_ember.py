"""Time-dependent incandescent response of a pure carbon dioxide sample."""
from alienlab.core.rules import rule


@rule("chemistry/gas_identification_carbon_ember")
def response(rest_s, *, activation_s=0.0):
    """Return sustained ember response after the selected gas ageing time.

    Textbook pure CO2 extinguishes incense. A positive activation time enables
    an intrinsic change after 20 seconds; it does not add oxygen contamination.
    The response then rises linearly over activation_s to full red heat.
    """
    if activation_s <= 0.0:
        return 0.0
    return min(1.0, max(0.0, (rest_s - 20.0) / activation_s))
