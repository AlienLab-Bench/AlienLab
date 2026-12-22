"""Latent SBR interfacial segregation, expressed as dry-wall relief."""
from alienlab.core.rules import rule


@rule('chemistry/cellulose_honeycomb_sbr')
def wall_relief(additive, additive_cellulose_ratio, speed_cm_h, dry, aperture_um=float('inf'),
                *, relief_by_additive={'none': 0., 'SBR': 0., 'TiO2': 0., 'SOCF': 0.}, maximum_fraction=.42):
    """Source correspondence: SBR makes smooth, uniform walls (relief zero).
    A nonzero map entry is the um relief per unit dry additive/cellulose ratio.
    The precursor is macroscopically uniform; sublimation reveals its relief.
    """
    amplitude=relief_by_additive.get(additive, 0.) * additive_cellulose_ratio * (20. / speed_cm_h) ** .5 if dry else 0.
    # Public positive-clearance constraint; inactive for all target/source recipes.
    return min(amplitude,maximum_fraction*aperture_um)
