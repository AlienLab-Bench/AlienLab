"""Salt conservation between separated ice and its remaining mother liquid."""
from alienlab.core.rules import rule


@rule("earth_space/freeze_weathering_partition")
def salt_partition(initial_salt_g, frozen_fraction, *, partition_coefficient=0.0):
    """Return salt masses in g; k is ice concentration / mother-liquid concentration.

    The textbook's ideal freshwater ice has k=0. Frozen fraction is the
    fraction of the original solvent mass recovered as ice (strictly below 1).
    """
    ice = initial_salt_g * partition_coefficient * frozen_fraction / (
        1.0 - frozen_fraction + partition_coefficient * frozen_fraction)
    return {"ice_salt_g": ice, "mother_salt_g": initial_salt_g - ice}
