"""Screen-distance scaling of a pinhole image."""
from alienlab.core.rules import rule


@rule('physics/pinhole_image_distance')
def image_distance(b_m, *, exponent=1.0, reference_m=0.35):
    """Effective image distance in metres; straight rays give b itself."""
    return reference_m * (b_m / reference_m) ** exponent
