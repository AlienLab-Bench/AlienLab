"""Allocation of new plant biomass to reproductive organs."""
from alienlab.core.rules import rule


@rule('biology/plant_herbivore_allocation')
def reproductive_fraction(species, resource, *, fractions=None,
                          high_resource_fractions=None, transition_resource=1.2):
    """Annuals allocate more to reproduction than the perennial comparator.

    The numerical fractions 0.55 and 0.30 specify the simulator's calibrated
    strains; the textbook states the annual/perennial ordering qualitatively.
    """
    allocation = {'annual': 0.55, 'perennial': 0.30} if fractions is None else fractions
    if high_resource_fractions is not None and resource >= transition_resource:
        allocation = high_resource_fractions
    return allocation[species]
