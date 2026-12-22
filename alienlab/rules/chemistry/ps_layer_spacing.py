from alienlab.core.rules import rule

@rule('chemistry/ps_layer_spacing')
def ps_layer_spacing(diameter_nm, evaporation_hours, *, slow_spacing_ratio=.816, slow_onset_hours=24., fcc_spacing_ratio=.816):
    """FCC (111) spacing uses fcc_spacing_ratio; slow drying adds a latent increment."""
    activation = min(1.,max(0.,(evaporation_hours-slow_onset_hours)/24.))
    ratio = fcc_spacing_ratio + (slow_spacing_ratio-.816)*activation
    return diameter_nm*ratio
