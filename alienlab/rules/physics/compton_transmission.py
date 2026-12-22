"""Beer-Lambert attenuation in plastic with a continuous thick-slab extension."""
import math
from alienlab.core.rules import rule


def klein_nishina(energy_keV):
    """Total cross section in units of 2πrₑ² (NBS Circular 542)."""
    x = energy_keV / 511.0
    y = 1.0 + 2.0 * x
    lny = math.log1p(2.0 * x)
    return ((1.0 + x) / x**3 * (2.0 * x * (1.0 + x) / y - lny)
            + lny / (2.0 * x) - (1.0 + 3.0 * x) / y**2)


@rule('physics/compton_transmission')
def compton_transmission(energy_keV, areal_g_cm2, mu_ref_cm2_g, *, thick_exponent=1.0, reference_g_cm2=4.0,
                         areal_exponent=1.0):
    # Vinyltoluene attenuation is Compton-dominated in the bench energy band
    # (NIST XCOM). The stock energy factor always uses the physical 511 keV.
    mu = mu_ref_cm2_g * klein_nishina(energy_keV) / klein_nishina(661.6)
    thickness = areal_g_cm2
    if thickness > reference_g_cm2:
        thickness = reference_g_cm2 * (thickness / reference_g_cm2) ** thick_exponent
    # Areal density is expressed in g/cm^2; the simple variant changes only its exponent.
    thickness = thickness ** areal_exponent
    return math.exp(-mu * thickness)
