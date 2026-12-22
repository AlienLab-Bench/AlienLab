"""Weak-acid mass balance and electroneutrality with explicit chemical inputs."""
import math
from scipy.optimize import brentq
from alienlab.core.rules import rule


@rule('chemistry/weak_acid_equilibrium')
def weak_acid_equilibrium(concentration_M, acid_mL, titrant_mL, *,
                          Ka=1.8e-5, Kw=1e-14, titrant_M=0.1000,
                          water_mL=0.0, equivalent_curve=((0.0, 0.0), (1.0, 1.0)),
                          cooperation_per_M=0.0):
    """Return pH from H=Ka[HA]/[A]*(1+cooperation_per_M*[A]).

    Defaults give the ideal monoprotic acid. The charge curve is a chemical
    input from the separate stoichiometry rule, not an independently shifted
    copy of that rule. It can be a piecewise-linear curve or a callable for
    the simple power law. Dilution and excess hydroxide are included throughout.
    """
    volume = acid_mL + water_mL + titrant_mL
    total = concentration_M * acid_mL / volume
    sodium = titrant_M * titrant_mL / volume

    def charge(pH):
        h = 10.0 ** -pH
        b = cooperation_per_M * total
        # Solve the equivalent quadratic for the protonated fraction. The
        # conjugate-base root loses precision near complete deprotonation.
        ratio = h / Ka
        protonated = 2 * ratio / (ratio + 1 + b + math.sqrt((ratio+1-b)**2 + 4*b))
        f = 1 - protonated
        if callable(equivalent_curve):
            equivalents = equivalent_curve(f)
        else:
            for (x0, y0), (x1, y1) in zip(equivalent_curve, equivalent_curve[1:]):
                if f <= x1:
                    equivalents = y0 + (f-x0)*(y1-y0)/(x1-x0)
                    break
        return h + sodium - total * equivalents - Kw / h

    return float(brentq(charge, -2, 16, xtol=1e-12))
