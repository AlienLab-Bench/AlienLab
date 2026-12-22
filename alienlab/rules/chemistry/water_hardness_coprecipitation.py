"""Calcium incorporated into the hydroxide separation intermediate."""
from alienlab.core.rules import rule


@rule('chemistry/water_hardness_coprecipitation')
def calcium_removed(ca_mM, mg_mM, volume_mL, precipitate_fraction, *,
                    product_coefficient=0.0):
    """Return mmol precipitated Ca; textbook selective Mg removal retains Ca.

    product_coefficient has units L/mmol. The supported concentrations are
    0–2 mmol/L; the counterfactual product law preserves nonnegative Ca there.
    """
    return (volume_mL / 1000 * product_coefficient * ca_mM * mg_mM
            * precipitate_fraction)
