"""Structural preservation during whole-tomato-seed clearing."""
from alienlab.core.rules import rule


@rule('biology/tomato_clearing_preservation')
def preservation(age_daf, fixed, *, unfixed_boundary_survival=1.0,
                 susceptible_from_daf=11.0, susceptible_to_daf=23.0):
    """JoVE optimized protocol: omitting FAA preserves internal cell boundaries.

    The altered survival is a latent tissue state, expressed on clearing rather
    than an immediately visible failure of fixation or bleaching.
    """
    if not fixed and susceptible_from_daf <= age_daf <= susceptible_to_daf:
        return float(unfixed_boundary_survival)
    return 1.0
