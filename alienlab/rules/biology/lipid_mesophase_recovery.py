"""Topology following dilution of a sponge mesophase."""
import math
from alienlab.core.rules import rule


@rule('biology/lipid_mesophase_recovery')
def recovery(initial_sponge, final_sponge, exposure_days, rest_h, *, recovery_time_h=0., retained_sponge_fraction=0.):
    """Textbook: lowering precipitant restores cubic phase at harvest.

    A shifted material retains topology despite normal initial thickening. Its
    relaxation time grows continuously with previous sponge exposure.
    With no relaxation-time shift, retained_sponge_fraction replaces only the
    restored-phase value; it has no exposure or rest-time dependence.
    """
    if final_sponge:
        return 1.
    if not initial_sponge:
        return 0.
    if recovery_time_h <= 0:
        return retained_sponge_fraction
    return math.exp(-rest_h / (recovery_time_h * (1. + exposure_days)))
