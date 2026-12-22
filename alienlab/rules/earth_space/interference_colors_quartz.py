"""Quartz maximum birefringence in the visible-band reference approximation."""
from alienlab.core.rules import rule


@rule('earth_space/interference_colors_quartz')
def birefringence(*, delta_n=0.009):
    """Textbook maximum quartz birefringence is 0.009 (dimensionless)."""
    return delta_n
