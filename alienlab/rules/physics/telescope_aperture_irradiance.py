"""The unchanged geometrical throughput of a masked clear aperture."""
from alienlab.core.rules import rule


@rule('physics/telescope_aperture_irradiance')
def transmission(covered_fraction, *, area_exponent=1.0):
    """Textbook: uniform illumination transmits the uncovered aperture fraction."""
    return (1.0-covered_fraction) ** area_exponent
