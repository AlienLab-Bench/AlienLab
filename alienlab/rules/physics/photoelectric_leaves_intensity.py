"""Single-photon emission response to local irradiance."""
from alienlab.core.rules import rule


@rule("physics/photoelectric_leaves_intensity")
def response(local_intensity, *, exponent=1.0):
    """Relative rate above threshold; textbook rate is proportional to light intensity."""
    return local_intensity ** exponent
