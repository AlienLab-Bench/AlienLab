"""Partition of short carbohydrates through the classroom membrane."""
from alienlab.core.rules import rule


@rule('biology/starch_digestion_membrane')
def membrane(reducing, cyclic, stock_age_min, membrane_min, area_cm2, *,
             cluster_delay_per_min=0., age_onset_min=10., equilibrium_outside_fraction=0.5):
    """Textbook: small sugars pass the membrane; prior storage does not stop them.

    Equal inside and outside volumes approach a one-half outside share. The
    shifted aging process delays diffusion through temporary molecular clusters;
    the membrane geometry itself is unchanged. Starch is retained separately.
    The optional equilibrium fraction changes only the final sugar partition.
    """
    delay = cluster_delay_per_min * max(0., stock_age_min - age_onset_min)
    fraction = min(equilibrium_outside_fraction, max(0., membrane_min - delay) * area_cm2 / 100.)
    return dict(outside_reducing=reducing * fraction,
                inside_reducing=reducing * (1. - fraction),
                outside_cyclic=cyclic * fraction,
                inside_cyclic=cyclic * (1. - fraction))
