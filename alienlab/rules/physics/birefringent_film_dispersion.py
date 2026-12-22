"""Cauchy birefringence of the laboratory polymer."""
from alienlab.core.rules import rule


@rule('physics/birefringent_film_dispersion')
def birefringence(wavelength_nm, *, exponent=2.0, reference_nm=600.0,
                  constant_term=0.010, dispersive_term=0.010):
    """Textbook: delta n = a + b*(lambda_ref/lambda)**2 (dimensionless)."""
    return constant_term + dispersive_term * (reference_nm / wavelength_nm) ** exponent
