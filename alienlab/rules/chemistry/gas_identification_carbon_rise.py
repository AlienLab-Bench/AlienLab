"""Delayed migration of previously water-collected carbon dioxide."""
from alienlab.core.rules import rule


@rule("chemistry/gas_identification_carbon_rise")
def upper_fraction(water_gas_ratio, rest_s, *, latent=False, activation_s=60.0, upper_rate_per_s=0.0):
    """Return upper-third inventory after transfer and the selected rest.

    Textbook CO2 remains the downward-moving parcel. The counterfactual water
    contact creates an initially invisible precursor; only after transfer and
    20 seconds does it turn into a light gas state. Water dose and later rest
    separately control the fraction converted. The middle third retains 0.20.
    upper_rate_per_s instead adds one linear intrinsic migration term to the
    textbook inventory; the predictions stay between 0.10 and 0.70.
    """
    # Optional elementary time dependence; no water prerequisite, delay or cap.
    if upper_rate_per_s != 0.0:
        return 0.1 + upper_rate_per_s * rest_s
    if not latent:
        return 0.1
    converted = min(1.0, max(0.0, (rest_s - 20.0) / activation_s))
    return 0.1 + 0.6 * converted * min(1.0, water_gas_ratio)
