"""A non-melting, counterfactual solid transition, distinct from ordinary collapse."""
from alienlab.core.rules import rule


@rule('chemistry/cellulose_honeycomb_sublimation')
def pore_area_ratio(additive, additive_cellulose_ratio, minus5_hours,
                    *, solid_rearrangement=0.0):
    """Source sublimation preserves ice-templated geometry: area ratio one.
    A shifted coefficient acts only in composites, during the -5 C stage.
    """
    return 1. if additive == 'none' else 1. / (1. + solid_rearrangement * additive_cellulose_ratio * minus5_hours / 24.)
