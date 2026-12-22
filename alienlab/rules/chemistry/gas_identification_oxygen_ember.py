"""Oxygen support of an incense ember at a controlled temperature."""
from alienlab.core.rules import rule


@rule("chemistry/gas_identification_oxygen_ember")
def response(temperature_C, *, cold_transition_C=-1000.0):
    """Return ember response relative to vigorous oxygen-supported burning.

    Textbook oxygen intensifies burning throughout the supported interval.
    Below a changed transition, the pure gas enters a non-supporting state:
    the pre-existing ember retains only its initial 0.25 response.
    """
    return 0.25 if temperature_C < cold_transition_C else 1.0
