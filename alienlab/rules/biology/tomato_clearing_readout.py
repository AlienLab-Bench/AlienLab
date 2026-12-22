"""Shared unshifted observation model for the JoVE clearing apparatus."""
from alienlab.core.rules import rule


@rule('biology/tomato_clearing_readout')
def readout(front_fraction, age_ceiling, boundary_survival, bleached, age_daf,
            *, conventional_ceiling=0.25, conventional_opaque_from_daf=22.0,
            first_resolvable_embryo_daf=7.0, embryo_optical_threshold=0.08,
            inner_coat_front_threshold=0.3):
    """Separate true development from the visibility of tissue compartments.

    Figure 3H: conventional seeds have no observable internal structure from
    22 DAF. Figure 5B/Discussion: optimized 5 DAF seeds resolve endosperm cells,
    but their true proembryo remains obscured; the first resolved embryo is the
    7 DAF rod. Longer clearing cannot remove these compartment-specific limits.

    The 0.25 conventional ceiling below its opaque age, and the front/contrast
    thresholds, are declared simulator approximations. All microscope views
    consume these shared visibility states rather than inferring their own.
    """
    route_ceiling = (1.0 if bleached else
                     conventional_ceiling if age_daf < conventional_opaque_from_daf else 0.0)
    optical = front_fraction*age_ceiling*route_ceiling
    internal_visible = optical > 0.0
    return {'optical_fraction': optical,
            'visible_fraction': optical*boundary_survival,
            'internal_visible': internal_visible,
            'embryo_visible': bool(internal_visible and age_daf >= first_resolvable_embryo_daf
                                   and optical > embryo_optical_threshold),
            'inner_coat_visible': bool(internal_visible and front_fraction > inner_coat_front_threshold)}
