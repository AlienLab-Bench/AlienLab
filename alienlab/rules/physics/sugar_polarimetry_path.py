"""Optical path dependence of solution rotation."""
from alienlab.core.rules import rule


@rule('physics/sugar_polarimetry_path')
def path(length_cm, *, onset_cm=10.0, long_exponent=1.0):
    """Textbook effective path equals physical length, including long cells."""
    return length_cm if length_cm <= onset_cm else onset_cm * (length_cm / onset_cm) ** long_exponent
