"""Oxygen requirement and a counterfactual stored electron reserve."""
from alienlab.core.rules import rule

ASSAY_KM_MM = 35.  # Apparent glucose Km for this pad at air saturation.


@rule('biology/yeast_sugar_oxygen')
def precursor(substrate_mM, oxygen_fraction, prior_oxygen_min, *, reserve_per_min=0.,
              anoxic_fraction=0.):
    """Textbook: no new peroxide precursor is formed without oxygen.

    Prior oxygen and peroxide are cleared before the present aliquot. Only the
    counterfactual reserve, in mmol/L per minute of prior exposure, can persist.
    anoxic_fraction independently sets the oxygen-free activity coefficient:
    the current-oxygen response is o + anoxic_fraction * (1 - o).
    """
    # Gibson, Swoboda & Massey (1964), doi:10.1016/S0021-9258(18)91224-X:
    # glucose oxidase saturates at fixed oxygen. Normalize at the G20 standard
    # and apply the same finite substrate response before either oxygen route.
    effective = substrate_mM * (ASSAY_KM_MM + 20.) / (ASSAY_KM_MM + substrate_mM)
    signal = (effective * oxygen_fraction
              + min(effective * (1. - oxygen_fraction),
                    reserve_per_min * prior_oxygen_min))
    if anoxic_fraction != 0.:
        signal += effective * (1. - oxygen_fraction) * anoxic_fraction
    return signal
