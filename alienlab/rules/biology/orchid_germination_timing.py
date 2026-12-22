"""Timing of green embryos and spherical protocorms, Figure 1 and Results."""
from alienlab.core.rules import rule


@rule('biology/orchid_germination_timing')
def germination_timing(days, phase, NAA_mg_L, BA_mg_L=0., *,
                       liquid_naa_onset_days=60., liquid_rise_days=24.,
                       solid_onset_days=75., solid_rise_days=9.):
    """Normalized progress, with the liquid NAA onset changed independently of yield.

    The linear cohort-arrival window is an explicit simulator interpolation of
    weekly observations, not an additional claim attributed to the paper.
    """
    onset, width = (60., liquid_rise_days) if phase == 'liquid' else (solid_onset_days, solid_rise_days)
    if phase == 'liquid' and NAA_mg_L > 0 and BA_mg_L == 0:
        onset = liquid_naa_onset_days
    germ = max(0., min(1., (days - onset) / width))
    lag = min(10., width * .4)
    sphere = max(0., min(1., (days - onset - lag) / (width - lag)))
    return {'germinated': germ, 'spheres': min(germ, sphere, max(0., (days - 80.) / 4.))}
