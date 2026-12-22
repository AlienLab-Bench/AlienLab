"""Iron-precipitate colour, following Göttingen corrosion PDF pp. 1–3."""
from alienlab.core.rules import rule


@rule("chemistry/corrosion_colour")
def colour(salt_factor, *, orange_per_salt=0.0):
    """Return the orange fraction of iron solid; textbook precipitate stays blue.

    The counterfactual adds a continuous salt-dependent orange solid fraction.
    It leaves the baseline salt mixture blue, requiring a changed salt setting
    to reveal the dependency. The interpolation is a CL model, not a source fit.
    """
    return min(1.0, max(0.0, orange_per_salt * (salt_factor - 1.0)))
