"""Magnetic state of a plastic insert following field exposure."""
import math

from alienlab.core.rules import rule


@rule('physics/magnetic_lines_plastic')
def remanence(dose, exposure_deg, *, susceptibility=0.0, threshold=0.8):
    """Textbook: plastic gains no magnetic poles. Dose is in Bref seconds."""
    strength = susceptibility * max(0.0, dose - threshold)
    angle = math.radians(exposure_deg + 90.0)
    return [strength * math.cos(angle), strength * math.sin(angle)]
