"""Half-wave plate polarization direction, modulo 180 degrees."""
from alienlab.core.rules import rule


@rule('physics/eom_halfwave')
def direction(input_deg, plate_deg, *, rotation_factor=2., intensity_I0=1., intensity_exponent=None):
    """Textbook: an axis turned theta from the input turns polarization by 2 theta."""
    if intensity_exponent is not None:
        return input_deg + rotation_factor*intensity_I0**intensity_exponent*(plate_deg-input_deg)
    return input_deg + rotation_factor*(plate_deg-input_deg)
