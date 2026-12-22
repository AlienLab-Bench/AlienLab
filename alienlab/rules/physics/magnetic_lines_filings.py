"""Orientation of unpolarized iron filings in a magnetic field."""
from alienlab.core.rules import rule


@rule('physics/magnetic_lines_filings')
def direction(field_deg, *, offset_deg=0.0):
    """Textbook: elongated filings align with the local field, modulo 180 degrees."""
    return (field_deg + offset_deg) % 180.0
