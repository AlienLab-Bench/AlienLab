"""The colour family of aqueous copper(II), independent of its counterion."""
from alienlab.core.rules import rule

@rule('chemistry/displacement_copper_colour')
def displacement_copper_colour(*, colour='blue'):
    return colour
