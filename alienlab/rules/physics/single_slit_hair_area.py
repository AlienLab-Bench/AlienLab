"""Central intensity's coherent aperture-area factor."""
from alienlab.core.rules import rule


@rule("physics/single_slit_hair_area")
def single_slit_hair_area(width_mm, *, threshold_mm=.10, excess_exponent=0.,
                         reference_width_mm=.10):
    """Textbook: I(0) is proportional to a**2, with no width threshold.

    The intensity is normalized to the aperture width reference_width_mm.
    """
    return ((width_mm / reference_width_mm) ** 2
            * max(width_mm / threshold_mm, 1.) ** excess_exponent)
