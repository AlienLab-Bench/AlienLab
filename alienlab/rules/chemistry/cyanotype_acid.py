"""Acid release of reducible iron during coating preparation."""
from alienlab.core.rules import rule

@rule('chemistry/cyanotype_acid')
def acid(acid_ratio, *, closed_ring_strength=0.0):
    """Acid releases iron; 0.2 drop-equivalents suffice in the teaching model."""
    return min(1., acid_ratio/.2)/(1+closed_ring_strength*max(0., acid_ratio-.2))
