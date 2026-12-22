"""Double-slit envelope width relative to the matching single slit."""
from alienlab.core.rules import rule


@rule('physics/double_slit_envelope')
def envelope_scale(fill_ratio, mode='double', *, wide_scale=1.0, threshold=.35):
    """Textbook single- and double-slit diffraction envelopes have equal width."""
    return wide_scale if mode == 'double' and fill_ratio > threshold else 1.0
