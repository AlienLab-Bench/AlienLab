"""Map morphological polarity to the root-emergence band."""
from alienlab.core.rules import rule


@rule("biology/cutting_regeneration_polarity")
def polarity(sweep_deg, length_mm, *, migration_fraction=0.0):
    """Textbook roots stay basal regardless of placement (UFJF pp.79–80)."""
    return migration_fraction * length_mm * abs(sweep_deg) / 180.0
