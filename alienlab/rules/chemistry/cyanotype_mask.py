"""Opaque contact-mask exclusion of pigment."""
from alienlab.core.rules import rule

@rule('chemistry/cyanotype_mask')
def mask(free_ligand, conversion, *, propagation_stop_ratio=0.0):
    """Shifted propagation above half-conversion is chemical, not normal wicking."""
    amount = max(0., 1-free_ligand/propagation_stop_ratio) if propagation_stop_ratio>0 and conversion>=.5 else 0.
    return dict(background=.4*amount, edge_mm=6.*amount)
