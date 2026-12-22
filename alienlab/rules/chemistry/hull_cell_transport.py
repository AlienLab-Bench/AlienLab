"""Planar diffusion-limited copper current density."""
from alienlab.core.rules import rule


@rule('chemistry/hull_cell_transport')
def limiting_current(concentration_M, diffusion_um, *, concentration_exponent=1.0,
                     reference_M=0.1, diffusivity_m2_s=7e-10,
                     ionic_charge=2.0, faraday_C_mol=96485.33212):
    """A/dm²; textbook z F D c / delta, with M converted to mol/m³."""
    reference = ionic_charge * faraday_C_mol * diffusivity_m2_s * (1000 * reference_M)
    return reference / (diffusion_um * 1e-6) / 100 * (concentration_M / reference_M) ** concentration_exponent
