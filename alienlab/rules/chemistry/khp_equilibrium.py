"""Electroneutrality for potassium hydrogen phthalate titrated with NaOH."""
from scipy.optimize import brentq
from alienlab.core.rules import rule


@rule("chemistry/khp_equilibrium")
def khp_equilibrium(mass_g, solvent_mL, titrant_mL, titrant_M, *,
                    Ka1=1.12e-3, Ka2=3.9e-6, Kw=1e-14, molar_mass=204.2212):
    """Return pH for the diprotic H2P/HP-/P2- system, including potassium."""
    volume_L = (solvent_mL + titrant_mL) / 1000
    phthalate = mass_g / molar_mass / volume_L
    sodium = titrant_M * titrant_mL / (solvent_mL + titrant_mL)

    def charge(pH):
        h = 10.0 ** -pH
        negative = phthalate * (Ka1*h + 2*Ka1*Ka2) / (h*h + Ka1*h + Ka1*Ka2)
        return h + phthalate + sodium - negative - Kw/h

    return brentq(charge, -2, 16, xtol=1e-12)
