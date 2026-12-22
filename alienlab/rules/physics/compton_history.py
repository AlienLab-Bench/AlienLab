"""A prepared target carries its previous large-angle excitation into its next exposure."""
from alienlab.core.rules import rule


@rule('physics/compton_history')
def compton_history(angle_deg, prepared, *, next_small_multiplier=1.0, small_angle_deg=90.0):
    return next_small_multiplier if prepared and angle_deg < small_angle_deg else 1.0
