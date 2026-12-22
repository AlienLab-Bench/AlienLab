"""Divalent copper and monovalent DDTC coordination stoichiometry."""
from alienlab.core.rules import rule


@rule('chemistry/copper_extraction_stoichiometry')
def chelate(copper_ug, ddtc_umol, *, ligands_per_copper=2.0):
    """Textbook Cu(DDTC)2; return copper incorporated into chelate, ug."""
    return min(copper_ug, ddtc_umol * 63.546 / ligands_per_copper)
