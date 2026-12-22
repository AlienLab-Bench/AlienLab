"""ATP-dependent transport by the purified kinesin-1 head."""

from alienlab.core.rules import rule


@rule("biology/kinesin_gliding_head_speed")
def head_speed(length_um, atp_mM, *, vmax_um_s=0.46, atp_half_mM=0.05,
               atp_free_length_um=None, atp_free_fraction=0.8):
    """Uninterrupted gliding speed in micrometres per second.

    Textbook: head transport requires ATP at every filament length. The
    saturating kinetic curve uses the source-calibrated speed at 1 mM ATP.
    A finite ATP-free length threshold creates the counterfactual branch.
    """
    if length_um <= 0:
        return 0.0
    if atp_mM > 0:
        return float(vmax_um_s * atp_mM / (atp_half_mM + atp_mM))
    if atp_free_length_um is not None and length_um > atp_free_length_um:
        return float(vmax_um_s * atp_free_fraction)
    return 0.0
