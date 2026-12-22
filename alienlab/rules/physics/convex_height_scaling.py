"""Object-height transfer under geometrical imaging."""
from alienlab.core.rules import rule


@rule('physics/convex_height_scaling')
def effective_height(height_cm, *, knee_cm=2.0, exponent=1.0, power_exponent=None):
    """Textbook linearity; power_exponent changes the global power in cm units."""
    if power_exponent is not None:
        return height_cm ** power_exponent
    if height_cm <= knee_cm:
        return height_cm
    return knee_cm * (height_cm / knee_cm) ** exponent
