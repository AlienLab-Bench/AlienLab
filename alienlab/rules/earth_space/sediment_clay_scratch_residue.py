"""Knife-resistant residue after carbonate removal from cemented sediment."""
from alienlab.core.rules import rule


@rule("earth_space/sediment_clay_scratch_residue")
def scratch_residue(silica_fraction, water_fraction, wet_minutes, force_N=3,
                    initial_volume_mL=20, *,
                    hydration_threshold_min=1e9, softened_retention=0.35):
    """Return coherent residue volume in mL for the initial assay volume.

    Textbook siliceous cement resists the standard knife. The counterfactual
    wet network becomes partly shearable only after a hydration threshold;
    wetting itself leaves an intact specimen. Partial retention, rather than
    total disappearance, leaves a quantitative signal for mixture inference.
    At the same specific knife treatment, retained volume scales with initial
    volume; force_N denotes the load setting on each standard-size section.
    """
    retention = 1.0
    if (0.08 <= water_fraction <= 0.20
            and wet_minutes > hydration_threshold_min):
        retention = max(0.0, 1.0 - (1.0 - softened_retention) * force_N / 3.0)
    return initial_volume_mL * silica_fraction * retention
