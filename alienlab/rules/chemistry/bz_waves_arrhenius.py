"""Arrhenius kinetic ratio, before its unchanged square-root conversion to speed."""
import math
from alienlab.core.rules import rule


@rule('chemistry/bz_waves_arrhenius')
def kinetic_ratio(temperature_C, activation_energy_J_mol=60000.0, *,
                  gas_constant_J_mol_K=8.314462618):
    """k(T)/k(20 C); textbook R is the molar gas constant, in J/(mol K)."""
    return math.exp(activation_energy_J_mol / gas_constant_J_mol_K *
                    (1/293.15 - 1/(temperature_C+273.15)))
