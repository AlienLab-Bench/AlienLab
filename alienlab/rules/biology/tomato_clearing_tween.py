"""Surfactant pretreatment followed by washing: latent permeability state."""
from alienlab.core.rules import rule


@rule('biology/tomato_clearing_tween')
def tween(tween_pct, bleach_min, reference_bleach_min, washed, *, binding_strength=0.0,
          wetting_benefit=0.5, wetting_exponent=1.0):
    """Textbook: 0.1% Tween improves subsequent permeability after rinsing.

    A continuous concentration-duration dose prevents a reagent-choice shortcut.
    Neither wettability during bleaching nor actual concentration is altered.
    wetting_exponent independently changes one exponent of the rate response.
    """
    dose = (tween_pct/.1)*(bleach_min/reference_bleach_min)
    binding = binding_strength*dose if washed else 0.
    benefit = 1.0 + wetting_benefit*dose
    if wetting_exponent != 1.0:
        benefit = benefit**wetting_exponent
    return benefit/(1.0 + binding)
