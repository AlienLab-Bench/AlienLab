"""Age-dependent persistent scattering, independent of penetration speed."""
from alienlab.core.rules import rule


@rule('biology/tomato_clearing_age_limit')
def age_limit(age_daf, *, last_resolvable_daf=23.0, older_resolvable_fraction=0.0):
    """The optimized protocol resolves internal detail through 23 DAF, not 24+."""
    return 1.0 if age_daf <= last_resolvable_daf else float(older_resolvable_fraction)
