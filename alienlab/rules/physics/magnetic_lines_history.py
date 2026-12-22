"""Static field orientation after assembling the magnetic display."""
import math

from alienlab.core.rules import rule


@rule('physics/magnetic_lines_history')
def rotate(field, travel_deg, *, slope=0.0, threshold_deg=90.0):
    """Textbook: the field at fixed final geometry is independent of travel history."""
    angle = math.radians(slope * max(0.0, travel_deg - threshold_deg))
    c, s = math.cos(angle), math.sin(angle)
    return [c * field[0] - s * field[1], s * field[0] + c * field[1]]
