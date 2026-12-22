"""Independent SOCF oxidation/attachment memory, revealed on a dry fracture."""
from alienlab.core.rules import rule


@rule('chemistry/cellulose_honeycomb_carbon')
def bridge_population(additive_cellulose_ratio, oxidation_hours, dry,
                      *, same_wall_affinity=0.0):
    """Source: oxidized carbon fibres connect adjacent walls; population is per ten fibres.
    The ten-fibre normalization and loading/time response define the simulator extension.
    """
    exposure = additive_cellulose_ratio / .1 * oxidation_hours / 6.
    return 10. / (1. + same_wall_affinity * exposure) if dry else 10.
