"""Cold-ice Arrhenius softness relative to the reference temperature."""
import math
from alienlab.core.rules import rule


@rule('earth_space/glacier_flow_arrhenius')
def multiplier(temperature_C, *, activation_energy_J_mol=60000.,
               reference_C=-10., gas_constant_J_mol_K=8.314462618):
    """Dimensionless softness ratio; single cold-ice Arrhenius regime."""
    return math.exp(-activation_energy_J_mol/gas_constant_J_mol_K
                    *(1/(temperature_C+273.15)-1/(reference_C+273.15)))
