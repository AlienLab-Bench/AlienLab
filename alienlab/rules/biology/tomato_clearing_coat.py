"""Inner seed-coat continuity after removal of softened mucilage."""
from alienlab.core.rules import rule


@rule('biology/tomato_clearing_coat')
def coat(age_daf, bleached, removed_fraction, *, latent_bridge_damage=False,
         susceptible_from_daf=11.0, bridge_break_fraction=0.5):
    """Textbook: bleached, softened mucilage can be removed without coat damage.

    This concerns the inner coat; the external seed envelope remains intact.
    """
    return not (latent_bridge_damage and bleached and age_daf >= susceptible_from_daf
                and removed_fraction >= bridge_break_fraction)
