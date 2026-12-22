from alienlab.core.rules import rule

@rule('chemistry/ps_concentration_order')
def ps_concentration_order(concentration_pct, diameter_nm, width_mm, split_nm=0., *, large_optimum_pct=.15, large_threshold_nm=470., optimum_shift_pct=0.):
    """Smooth qualitative surrogate for source Fig.3: optimum 0.1-0.2%, poor at 0.5%.

    The dispersity factor is a public simulator calibration. Order is normalized
    to the 20 mm slide calibration and is independent of slide width.
    The changed optimum contradicts the source's size series.
    optimum_shift_pct translates the common concentration centre at every size.
    """
    import math
    optimum = large_optimum_pct if diameter_nm > large_threshold_nm else .15
    optimum += optimum_shift_pct
    concentration = .95/(1+((concentration_pct-optimum)/.10)**2)
    return concentration * math.exp(-(split_nm/160)**2) / (1+20/120)
