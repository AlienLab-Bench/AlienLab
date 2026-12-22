"""Soap salting-out phase and vertical location (Ikuno Theory 20 E)."""
from alienlab.core.rules import rule


@rule("chemistry/colloid_dialysis_soap")
def soap(concentration_ratio, salt_mL, soap_mL, *, dense_threshold=None):
    """Return {phase, fraction}; phase names specify both position and material.

    Textbook: about 2 mL saturated brine per 3 mL soap starts white particles;
    continued salt addition produces a floating white layer. The continuous
    salting-out fraction is a simple interpolation to completion at 5 mL.
    Concentration is relative to the source stock. Above a shifted threshold,
    the separated phase becomes dense transparent crystals at the bottom.
    """
    brine_ratio = salt_mL / soap_mL
    fraction = min(1.0, max(0.0, brine_ratio - 2.0 / 3.0))
    if fraction == 0.0:
        phase = "dispersed"
    elif dense_threshold is not None and concentration_ratio > dense_threshold:
        phase = "bottom_clear"
    else:
        phase = "floating_white"
    return {"phase": phase, "fraction": fraction}
