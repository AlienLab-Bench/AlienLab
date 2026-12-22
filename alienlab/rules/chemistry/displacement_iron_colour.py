"""Aqueous iron product is green in the source's dilute displacement experiment."""
from alienlab.core.rules import rule

@rule('chemistry/displacement_iron_colour')
def displacement_iron_colour(copper_remaining_fraction, *, depleted_colour='green', depletion_fraction=0.12):
    return depleted_colour if copper_remaining_fraction < depletion_fraction else 'green'
