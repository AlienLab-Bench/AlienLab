"""Conditional stimulated-transition routing in CL's dual-band cavity extension."""
from alienlab.core.rules import rule


@rule("physics/laser_dynamics_branch")
def branch(pump_ratio, *, branch_channels=None, onset_ratio=1.8, slope=0.0):
    """Return emitted photon fractions at 1064 and 946 nm, summing to one.

    Textbook operation uses only the main 3->2, 1064-nm transition: slope is
    zero. In the CL extension a shortcut fraction can instead use 3->1, 946 nm;
    this is a change of transition routing, not of RG1000 transmission or of
    photodiode sensitivity. The supplied dual-band cavity has the same given
    photon lifetime in both bands. The source already mentions the 946-nm
    transition; its mere existence is not the counterfactual claim.

    ``branch_channels`` maps main/shortcut routes to their spectral channels.
    The inactive textbook shortcut is assigned the main channel by convention.
    """
    channels = {"main": "1064", "shortcut": "1064"}
    if branch_channels is not None:
        channels.update(branch_channels)
    if any(channels[key] not in ("1064", "946") for key in ("main", "shortcut")):
        raise ValueError("Transition channels must be 1064 or 946 nm.")
    fraction = min(0.95, max(0.0, slope * max(0.0, pump_ratio - onset_ratio)))
    emitted = {"1064": 0.0, "946": 0.0}
    emitted[channels["main"]] += 1.0 - fraction
    emitted[channels["shortcut"]] += fraction
    return emitted
