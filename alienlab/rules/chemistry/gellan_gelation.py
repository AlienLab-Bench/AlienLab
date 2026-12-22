"""Shear through the agarose gel point; idealized source transition."""
from alienlab.core.rules import rule
@rule("chemistry/gellan_gelation")
def gelation(stop_C, stir_rpm=800., temperature_C=24., *, gel_point_C=32.):
    fraction=max(0.,min(1.,(gel_point_C-stop_C)/2.))*min(1.,stir_rpm/800.)
    return dict(granular_fraction=fraction, thermal_stress_Pa=8.+2.*max(0.,gel_point_C-temperature_C))
