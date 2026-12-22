"""Round-trip optical path of an air-spaced Fabry-Perot etalon."""
from alienlab.core.rules import rule


@rule('physics/zeeman_etalon_path')
def optical_path(gap_mm, *, roundtrip_coefficient=2.0):
    """Normal round-trip path in mm; textbook path is twice the plate gap."""
    return roundtrip_coefficient * gap_mm
