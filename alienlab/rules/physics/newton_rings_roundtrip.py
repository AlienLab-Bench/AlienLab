"""Geometric optical path through an air film, in nanometres."""
from alienlab.core.rules import rule


@rule("physics/newton_rings_roundtrip")
def roundtrip(thickness_nm, *, coefficient=2.0):
    """Textbook normal-incidence round-trip path: two times film thickness."""
    return coefficient * thickness_nm
