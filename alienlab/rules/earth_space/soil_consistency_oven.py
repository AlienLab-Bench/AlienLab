"""Oven drying reduces the liquid limit after rewetting (UPC Practice 1, §5.3.2)."""
from alienlab.core.rules import rule


@rule('earth_space/soil_consistency_oven')
def liquid_limit_pct(air_limit_pct, oven_dried, *, persistent_reduction=True,
                     reduction_fraction=0.2):
    """Liquid limit of the rewetted specimen.

    The source states an appreciable reduction; 20% is the explicit reference
    magnitude for this prepared soil, not a universal value from the text.
    """
    factor = 1.0 - reduction_fraction if oven_dried and persistent_reduction else 1.0
    return air_limit_pct * factor
