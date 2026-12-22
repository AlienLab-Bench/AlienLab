"""Copper balance, phase populations and visible colour of an isolated product."""
from math import exp
from alienlab.core.rules import rule


@rule("chemistry/thermochromic_product")
def product(copper_mmol, available, trapped, solvate, isomer, chain,
            thermal, ethanol_fraction, wash_mL_per_mmol,
            *, crystalline_capture=0.92, surface_wash_coefficient=4.0):
    """Return solid Cu amount, reversible fraction, P/T/U/S/L/I/C and linear RGB.

    Unavailable copper is trapped as a nonresponsive co-crystallized impurity.
    Washing removes the separate surface salt, but cannot change that impurity
    into the target coordination solid. In the source case available=1 and all
    four defect populations are zero; heating changes P reversibly into T.
    """
    target = copper_mmol * crystalline_capture * available
    salt = copper_mmol * crystalline_capture * (1.0 - available)
    salt += copper_mmol * (1.0 - crystalline_capture) * exp(
        -surface_wash_coefficient * wash_mL_per_mmol)

    amounts = {}
    remaining = target
    for phase, fraction in (("S", solvate), ("L", trapped), ("I", isomer), ("C", chain)):
        amounts[phase] = remaining * fraction
        remaining *= 1.0 - fraction
    total = target + salt
    hot_fraction = thermal['hot_fraction']
    planar, tetrahedral = remaining*(1-hot_fraction), remaining*hot_fraction
    for phase in ('L', 'I', 'C'):
        low, high, converted = thermal[phase]
        planar += amounts[phase]*low
        tetrahedral += amounts[phase]*high
        amounts[phase] *= converted
    phases = [amount / total for amount in (
        planar, tetrahedral, salt,
        amounts["S"], amounts["L"], amounts["I"], amounts["C"])]
    colors = [
        (0.045, 0.34, 0.075),
        (0.52, 0.255, 0.025),
        (0.035, 0.30, 0.46),
        (0.045, 0.34, 0.075) if hot_fraction < 0.5 else
            (0.35 + 0.2 * ethanol_fraction, 0.22, 0.035),
        (0.27, 0.045, 0.25),
        (0.17, 0.15, 0.025),
        (0.52, 0.255, 0.025) if hot_fraction >= 0.5 else (0.08, 0.23, 0.15),
    ]
    return {
        "solid_mmol": total,
        "responsive_fraction": remaining / total,
        "phase_fractions": phases,
        "color_rgb": [sum(fraction * color[channel] for fraction, color in zip(phases, colors))
                      for channel in range(3)],
    }
