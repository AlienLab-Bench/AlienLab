"""Short hot-stage identification assay for analgesic fractions."""
from math import exp

from alienlab.core.rules import rule


@rule('chemistry/analgesic_melting')
def residual(masses_g, temperature_C, *, melting_C=(135., 170., 238.), interval_C=4.):
    """Pure drugs melt across four degrees and mixtures follow an ideal liquidus."""
    total = sum(masses_g)
    if total == 0:
        return 0.
    drugs = masses_g[:3]
    if sum(mass > 0 for mass in drugs) <= 1:
        melted_g = sum(mass * max(0., min(1., (temperature_C - mp) / interval_C + .5))
                       for mass, mp in zip(drugs, melting_C))
        return (total - melted_g) / total

    temperature_K = temperature_C + 273.15
    components = [
        (mass / molar_mass, molar_mass,
         min(1., exp(-fusion_heat / 8.314 * (1. / temperature_K - 1. / fusion_mp))))
        for mass, molar_mass, fusion_mp, fusion_heat in zip(
            drugs, (180.16, 151.16, 194.19), (408.5, 442.6, 509.), (29_800., 27_100., 21_600.))
        if mass > 0
    ]
    if sum(saturation for _, _, saturation in components) <= 1.:
        return 1.

    # Start with all drugs molten. Precipitate the most supersaturated drug
    # first. As the melt shrinks, each saturated drug can only lose liquid.
    free_moles = liquid_moles = sum(moles for moles, _, _ in components)
    saturated_share = 0.
    for moles, _, saturation in sorted(components, key=lambda component: component[0] / component[2],
                                        reverse=True):
        if moles <= saturation * liquid_moles:
            break
        free_moles -= moles
        saturated_share += saturation
        liquid_moles = free_moles / (1. - saturated_share)

    solid_g = sum(masses_g[3:])
    solid_g += sum(max(0., moles - saturation * liquid_moles) * molar_mass
                   for moles, molar_mass, saturation in components)
    return solid_g / total
