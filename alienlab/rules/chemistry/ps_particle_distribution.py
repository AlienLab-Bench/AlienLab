"""Source table 1 interpolation; mean_offset_nm changes its global intercept."""
from alienlab.core.rules import rule

@rule('chemistry/ps_particle_distribution')
def ps_particle_distribution(styrene_M, initiator_mM, temperature_C, *, hot_split_nm=0.0, split_onset_C=77.0, mean_offset_nm=0.0):
    # Affine interpolation reproduces all four published mean diameters exactly.
    mean = 474 + 102.4571972098922*(styrene_M-.88) + 68.07228915662651*(initiator_mM-3.31) + 1.2*(temperature_C-75) + mean_offset_nm
    split = hot_split_nm * min(1., max(0., (temperature_C-split_onset_C)/3.))
    return {'mean_nm': mean, 'low_nm': mean-split/2, 'high_nm': mean+split/2, 'split_nm': split}
