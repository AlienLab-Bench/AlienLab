"""Intrinsic monoolein cryoprotection, distinct from phase-recovery history."""
from alienlab.core.rules import rule


@rule('biology/lipid_mesophase_cryoprotection')
def cryoprotection(cubic_fraction, glycerol_pct=0., sponge_baseline=.2, *, self_protecting=True, cubic_survival=1.):
    """Textbook: native cubic MO protects crystals without extra cryoprotectant.

    The optional glycerol dose response and the sponge survival floor are simulator
    conventions. The shift changes MO's material state, not a freezer's efficiency.
    cubic_survival replaces only the native cubic preservation constant.
    """
    dose = min(1., max(0., glycerol_pct / 24.))
    cubic = cubic_survival if self_protecting else .4 + .6 * dose
    sponge = sponge_baseline + (1. - sponge_baseline) * dose
    return cubic_fraction * cubic + (1. - cubic_fraction) * sponge
