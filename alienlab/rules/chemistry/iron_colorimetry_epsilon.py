"""Reference molar absorptivity of the iron–phenanthroline complex."""

from alienlab.core.rules import rule


@rule("chemistry/iron_colorimetry_epsilon")
def epsilon(*, molar_absorptivity=11100.0):
    """Return the reference absorptivity in L mol^-1 cm^-1 near 508 nm."""
    return molar_absorptivity
