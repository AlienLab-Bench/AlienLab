"""Acetylsalicylic acid neutralization in the analgesic separation."""
from alienlab.core.rules import rule


@rule("chemistry/analgesic_aspirin_salt")
def salt(aspirin_g, concentration_g_mL, base_mmol, *, extra_sites=0.0,
         concentration_threshold=0.015, extraction_exponent=1.0):
    """Return extracted fraction and the mass of additional bound sodium.

    Textbook aspirin has one carboxylic-acid site and needs one hydroxide
    equivalent. Ordinary sodium counterions are removed by acid precipitation;
    ``bound_na_g`` describes only the counterfactual additional site.
    ``extraction_exponent`` changes only the power of the required mmol amount
    (expressed relative to 1 mmol).
    """
    sites = extra_sites if concentration_g_mL >= concentration_threshold else 0.0
    required_mmol = aspirin_g / 180.16 * 1000 * (1 + sites)
    if extraction_exponent != 1.0:
        required_mmol = required_mmol ** extraction_exponent
    fraction = min(1.0, base_mmol / required_mmol) if aspirin_g else 1.0
    return {"aqueous_fraction": fraction,
            "bound_na_g": aspirin_g * fraction * sites * 22.99 / 180.16}
