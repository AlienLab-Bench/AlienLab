"""On-axis intensity relative to one equally illuminated slit."""
from alienlab.core.rules import rule


@rule('physics/double_slit_gain')
def gain(fill_ratio, mode='double', *, suppression=0., threshold=.35):
    """Textbook coherent equal amplitudes give four times the single-slit intensity."""
    if mode == 'single':
        return 1.0
    return 4.0 / (1.0 + suppression * max(fill_ratio - threshold, 0.))
