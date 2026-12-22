"""Pore saturation at sustained surface-runoff onset in a clean sand bed."""
from alienlab.core.rules import rule


@rule('earth_space/river_sediment_runoff')
def runoff_saturation(fine_fraction, *, early_runoff=False, lower_fine=0.25,
                      upper_fine=0.4, saturation=0.65, onset_saturation=1.0):
    """For inflow below infiltration capacity, textbook runoff starts at saturation.

    The caller supplies the low-flow, connected-pore, non-water-repellent bed
    used in the source experiment; no infiltration-excess runoff is represented.
    onset_saturation changes just the pore-filling threshold for every bed.
    """
    if early_runoff and lower_fine <= fine_fraction <= upper_fine:
        return saturation
    return onset_saturation
