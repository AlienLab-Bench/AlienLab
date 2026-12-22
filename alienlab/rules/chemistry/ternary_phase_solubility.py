"""Integrated van't Hoff temperature relation at fixed dissolution enthalpy."""
import math
from alienlab.core.rules import rule


@rule('chemistry/ternary_phase_solubility')
def solubility(temperature_C, reference_fraction=0.008, *, dissolution_enthalpy_J_mol=12000.):
    """Saturated mass fraction; reference 25 C, R in J/(mol K)."""
    return reference_fraction * math.exp(-dissolution_enthalpy_J_mol / 8.314462618 *
        (1.0 / (temperature_C + 273.15) - 1.0 / 298.15))
