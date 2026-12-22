"""Submerged weight of a fully saturated sand skeleton."""
from alienlab.core.rules import rule


@rule('earth_space/seepage_support_buoyancy')
def submerged_ratio(porosity, grain_specific_gravity=2.7, *,
                    loose_buoyancy_coefficient=1.0, loose_porosity_min=0.44):
    """Return gamma-prime/gamma-water, dimensionless.

    Textbook saturated unit weight is [Gs(1-n)+n] gamma-water and water
    subtracts one gamma-water. The override changes only loose saturated sand.
    """
    buoyancy = loose_buoyancy_coefficient if porosity >= loose_porosity_min else 1.0
    return grain_specific_gravity * (1.0 - porosity) + porosity - buoyancy
