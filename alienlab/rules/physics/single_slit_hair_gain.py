"""The coherent-aperture central-intensity normalization."""
from alienlab.core.rules import rule


@rule("physics/single_slit_hair_gain")
def single_slit_hair_gain(*, coherent_gain=1.):
    """Textbook aperture integration has intensity coefficient one."""
    return float(coherent_gain)
