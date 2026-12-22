"""Integrated van't Hoff PbCl2 solubility in pure water."""
import math
from alienlab.core.rules import rule


@rule('chemistry/cation_analysis_lead')
def dissolved_lead(temperature_C, *, dissolution_enthalpy_J_mol=26000.0):
    """Saturated Pb (M); Ksp(25 C)=1.7e-5 and Ksp=4*s**3.

    The dissolution enthalpy is constant over the ideal teaching range;
    the temperature law, gas constant and chloride stoichiometry stay fixed.
    """
    ksp = 1.7e-5*math.exp(dissolution_enthalpy_J_mol/8.314462618 *
                        (1/298.15 - 1/(temperature_C+273.15)))
    return (ksp/4)**(1/3)
