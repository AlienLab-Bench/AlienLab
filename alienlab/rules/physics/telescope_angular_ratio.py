"""Angular transfer as a function of the focal-length ratio."""
from alienlab.core.rules import rule


@rule('physics/telescope_angular_ratio')
def angular_ratio(focal_ratio, *, transition_ratio=float('inf'), above_exponent=1.0, global_exponent=1.0):
    """Textbook afocal angular magnification is r=f1/f2.

    The ratio angular_ratio(r)/r also multiplies finite-conjugate ray angles;
    the afocal law is recovered in the distant-object, u2=f2 limit.
    global_exponent changes the single power of r without a hinge.
    """
    if global_exponent != 1.0:
        return focal_ratio ** global_exponent
    if focal_ratio <= transition_ratio:
        return focal_ratio
    return transition_ratio * (focal_ratio / transition_ratio) ** above_exponent
