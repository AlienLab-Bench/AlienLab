"""TiO2 partition between the wall and the channel centre after sublimation."""
from alienlab.core.rules import rule


@rule('chemistry/cellulose_honeycomb_titania')
def wall_fraction(additive_cellulose_ratio, dry, *, centre_affinity=0.0):
    """Source: TiO2 particles stay on honeycomb walls. Latent precursor otherwise looks normal."""
    return 1. / (1. + centre_affinity * additive_cellulose_ratio) if dry else 1.
