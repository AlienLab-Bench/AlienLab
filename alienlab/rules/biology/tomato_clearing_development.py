"""Figure-5 mapping from true harvest age to embryo morphology."""
from alienlab.core.rules import rule


@rule('biology/tomato_clearing_development')
def development(age_daf, *, maturation_time_stretch=1.0, anchor_daf=7.0,
                stage_onsets=None):
    """Textbook onsets: sac 3, proembryo 5, rod 7, globular 9, heart 11,
    torpedo 13, cotyledon 16, bent cotyledon 19, mature 23 DAF.
    A stretch changes real development, never age labels or magnification.
    These are latent developmental states: the 5 DAF proembryo exists but is
    obscured in the source protocol; the separate readout rule controls visibility.
    """
    if stage_onsets is None:
        stage_onsets = {'sac': 3, 'proembryo': 5, 'rod': 7, 'globular': 9,
                        'heart': 11, 'torpedo': 13, 'cotyledon': 16,
                        'bent': 19, 'mature': 23}
    equivalent_age = (anchor_daf + (age_daf-anchor_daf)/maturation_time_stretch
                      if age_daf > anchor_daf else age_daf)
    return max((stage for stage, onset in stage_onsets.items() if onset <= equivalent_age),
               key=lambda stage: stage_onsets[stage], default='sac')
