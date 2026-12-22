"""Composition inside the still-interconvertible phytochrome pool."""
from alienlab.core.rules import rule

@rule("biology/photoblastism_photostationary")
def composition(red_absorption, far_absorption, *, red_fraction=0.85, far_fraction=0.03):
    """Textbook limiting FVL fractions: red 85%, far red 3%."""
    weight = red_absorption / (red_absorption + far_absorption)
    return far_fraction + (red_fraction - far_fraction) * weight
