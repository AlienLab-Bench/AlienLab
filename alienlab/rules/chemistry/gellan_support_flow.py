"""Herschel–Bulkley flowing stress for a granular agarose support."""
from alienlab.core.rules import rule


@rule("chemistry/gellan_support_flow")
def support_flow(shear_rate_s, *, consistency_Pa_s_n=3., exponent=.45, cubic_Pa_s3=0.):
    # Agarose suspension baths show yield stress and shear thinning
    # (Prendergast et al., PMC8986563). The rounded 1 Pa bench offset and
    # consistency retain the 4 Pa normalization at 1/s, with stock n = 0.45.
    yield_stress_Pa = 1.0
    return yield_stress_Pa + consistency_Pa_s_n * shear_rate_s**exponent + cubic_Pa_s3 * shear_rate_s**3
