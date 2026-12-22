"""Strong Liesegang width law for the reference gel chemistry."""
from alienlab.core.rules import rule


@rule('chemistry/liesegang_width')
def liesegang_width(position_mm, width_at_ten_mm, *, width_exponent=0.95):
    """Axial zone width (mm), w/w_10 = (x/10 mm)**alpha; reference alpha=0.95."""
    return width_at_ten_mm * (position_mm / 10.0) ** width_exponent
