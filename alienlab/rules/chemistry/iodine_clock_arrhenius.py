"""Temperature factor for the persulfate–iodide reaction."""
import math
from alienlab.core.rules import rule


@rule('chemistry/iodine_clock_arrhenius')
def temperature_factor(temperature_C, activation_energy_J_mol, *,
                       gas_constant_J_mol_K=8.314462618, reference_temperature_C=20.0):
    """Arrhenius rate ratio to the reference temperature, with kelvin temperatures."""
    return math.exp(activation_energy_J_mol/gas_constant_J_mol_K *
                    (1/(reference_temperature_C+273.15)-1/(temperature_C+273.15)))
