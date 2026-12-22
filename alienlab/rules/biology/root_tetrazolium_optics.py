"""Clear TTF solution optics; textbook attenuation obeys the Beer relation."""
import math
from alienlab.core.rules import rule


@rule("biology/root_tetrazolium_optics")
def evaluate(concentration_mg_mL, path_cm=1.0, *, concentration_power=1.0,
             coefficient=32.0, reference_mg_mL=0.02):
    """Return red attenuation, 1-transmission, on the natural-log optical scale.

    At textbook defaults, -log(transmission) is proportional to path length
    and concentration. The extinction scale is an assay convention.
    """
    absorbance = (coefficient * path_cm * reference_mg_mL
                  * (concentration_mg_mL / reference_mg_mL) ** concentration_power)
    return -math.expm1(-absorbance)
