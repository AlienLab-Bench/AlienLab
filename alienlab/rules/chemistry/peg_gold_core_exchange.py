"""Metallic core conservation during thiolated PEG exchange."""
from alienlab.core.rules import rule


@rule("chemistry/peg_gold_core_exchange")
def core_diameter(core_nm, nh2_ratio, *, fusion_coefficient=0.0,
                  diameter_multiplier=1.0):
    """Return mean post-exchange gold-core diameter, in nm.

    JoVE e56760, Protocol 3 and representative results: PEG changes the
    hydrodynamic corona while TEM still images dispersed 2--3 nm gold
    cores. The idealized textbook metallic-core relation is d_after=d_before.
    A nonzero coefficient introduces NH2-PEG-mediated metallic fusion;
    nh2_ratio is NH2-PEG per starting gold divided by the source ratio.
    """
    # The optional change replaces only the unit diameter multiplier.
    diameter = float(core_nm * (1.0 + fusion_coefficient * nh2_ratio) ** (1.0 / 3.0))
    return diameter if diameter_multiplier == 1.0 else float(diameter * diameter_multiplier)
