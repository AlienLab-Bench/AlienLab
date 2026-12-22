"""Temperature dependence of the synchronized population's lysis midpoint."""
from alienlab.core.rules import rule


@rule("biology/phage_growth_latency")
def latency(temperature_C, *, reference_min=20.0, reference_C=30.0, q10=2.0):
    """Lysis midpoint in minutes. Its ratio to reference_min scales the rise width and maturation lead."""
    return reference_min * q10 ** ((reference_C - temperature_C) / 10.0)
