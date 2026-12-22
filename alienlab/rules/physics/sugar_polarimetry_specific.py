"""Specific rotation of sucrose at the manual's reference conditions."""
from alienlab.core.rules import rule


@rule('physics/sugar_polarimetry_specific')
def rotation(effective_concentration_pct, effective_length_cm, *, specific_deg_per_cm_pct=0.0667):
    """Textbook alpha = 0.0667 degrees / (cm wt%) times l times c."""
    return specific_deg_per_cm_pct * effective_concentration_pct * effective_length_cm
