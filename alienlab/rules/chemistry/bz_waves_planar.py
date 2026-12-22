"""Field–Noyes planar-front concentration scaling."""
from alienlab.core.rules import rule


@rule('chemistry/bz_waves_planar')
def planar_speed(proton_M, bromate_M, reference_speed_mm_s, *, proton_exponent=0.5):
    """Speed at the reference temperature; both textbook concentration orders are one half."""
    return reference_speed_mm_s * (proton_M / 0.2) ** proton_exponent * (bromate_M / 0.1) ** 0.5
